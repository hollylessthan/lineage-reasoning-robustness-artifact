"""Compute camera-ready sensitivity and audit checks for the paper reproducer."""
from collections import deque
from fractions import Fraction
from itertools import permutations
import math
from pathlib import Path
import statistics

import networkx as nx

from lineage_robustness.predraft_analysis import path_multiplicity_fraction
from lineage_robustness.spider_replication import load_project_model_graph, to_nx
from lineage_robustness.verification_priority import spearman


def exact_edge_betweenness(graph):
    """Unnormalized directed Brandes scores with exact shortest-path fractions."""
    scores = dict.fromkeys(graph.edges, Fraction(0))
    for source in graph:
        predecessors = {source: []}
        distance = {source: 0}
        path_count = {source: 1}
        queue = deque([source])
        order = []
        while queue:
            node = queue.popleft()
            order.append(node)
            next_distance = distance[node] + 1
            for target in graph.successors(node):
                if target not in distance:
                    distance[target] = next_distance
                    path_count[target] = 0
                    predecessors[target] = []
                    queue.append(target)
                if distance[target] == next_distance:
                    path_count[target] += path_count[node]
                    predecessors[target].append(node)
        dependency = dict.fromkeys(order, Fraction(0))
        for target in reversed(order):
            for node in predecessors[target]:
                contribution = Fraction(path_count[node], path_count[target]) * (
                    1 + dependency[target]
                )
                scores[node, target] += contribution
                dependency[node] += contribution
    return scores


def audit_budget(severity, scores):
    """Exact expectation for uniform selection within the cutoff score tie."""
    budget = max(1, math.ceil(len(severity) / 10))
    total = sum(severity)
    cutoff = sorted(scores, reverse=True)[budget - 1]
    above = [impact for impact, score in zip(severity, scores) if score > cutoff]
    tied = [impact for impact, score in zip(severity, scores) if score == cutoff]
    remaining = budget - len(above)
    if not total:
        return Fraction(0), Fraction(0)
    oracle = Fraction(sum(sorted(severity, reverse=True)[:budget]), total)
    proxy = (sum(above) + Fraction(remaining, len(tied)) * sum(tied)) / total
    return oracle, proxy


def summarize(rows, minimum_depth, field):
    subset = [
        row for row in rows
        if row["depth"] >= minimum_depth and row[field] is not None
    ]
    return {
        "n": len(subset),
        "rho": spearman(
            [row["m"] for row in subset],
            [1 - row[field] for row in subset],
        ),
    }


def exact_permutation_pvalue(rows, field):
    """Enumerate all two-sided permutations for the eight-project Workday check."""
    multiplicity = [row["m"] for row in rows]
    gaps = [1 - row[field] for row in rows]
    observed = abs(spearman(multiplicity, gaps))
    extreme = sum(
        abs(spearman(multiplicity, ordering)) >= observed - 1e-15
        for ordering in permutations(gaps)
    )
    return extreme / math.factorial(len(gaps))


def project_checks(spider_root: Path, record: dict) -> dict:
    """Use the regenerated, verified Spider summary for per-edge severity."""
    name = record["project"]
    depth = record["model_longest_path"]
    graph = load_project_model_graph(spider_root / name)
    network = to_nx(graph)
    scores = exact_edge_betweenness(network)
    networkx_scores = nx.edge_betweenness_centrality(network, normalized=False)
    if any(
        not math.isclose(float(score), networkx_scores[edge], rel_tol=1e-12)
        for edge, score in scores.items()
    ):
        raise AssertionError(f"{name}: exact betweenness differs from NetworkX")

    edges = record["per_edge"]
    severity = [row["nonlocal_incorrect_elements"] for row in edges]
    lost = [row["lost_reachability_pairs"] for row in edges]
    betweenness = [scores[tuple(row["edge_index"])] for row in edges]
    project = {
        "project": name,
        "depth": depth,
        "edges": len(edges),
        "m": path_multiplicity_fraction(graph)["multi_path_fraction"],
        "rho_s": spearman(severity, betweenness),
        "rho_l": spearman(lost, betweenness),
    }
    if depth >= 2 and len(edges) >= 5:
        oracle, proxy = audit_budget(severity, betweenness)
        project["exact_coverage"] = 100 * float(oracle)
        project["betweenness_coverage"] = 100 * float(proxy)
        project["audit_gap_pp"] = 100 * float(oracle - proxy)
    return project


def camera_ready_checks(spider_root: Path, summary: dict) -> dict:
    projects = [
        project_checks(spider_root, record)
        for record in summary["projects"]
        if record["status"] == "eligible"
    ]
    workday = ("workday001", "workday002")
    distinct_deep = [
        row for row in projects if row["depth"] >= 3 and row["project"] not in workday
    ]
    gaps = [row["audit_gap_pp"] for row in projects if "audit_gap_pp" in row]
    fields = ("rho_s", "rho_l")
    return {
        "rank_gap_by_depth": {
            str(depth): {field: summarize(projects, depth, field) for field in fields}
            for depth in (0, 2, 3)
        },
        "workday_sensitivity": {
            excluded: {
                field: summarize(
                    [row for row in projects if row["project"] != excluded], 3, field
                )
                for field in fields
            }
            for excluded in workday
        },
        "without_workday": {
            field: {
                **summarize(distinct_deep, 3, field),
                "exact_two_sided_p": exact_permutation_pvalue(distinct_deep, field),
            }
            for field in fields
        },
        "multiplicity_above_5pct": {
            field: {
                **summarize([row for row in projects if row["m"] > 0.05], 3, field),
                "exact_two_sided_p": exact_permutation_pvalue(
                    [row for row in projects if row["depth"] >= 3 and row["m"] > 0.05], field
                ),
            }
            for field in fields
        },
        "verification": {
            "n": len(gaps),
            "ties": gaps.count(0),
            "mean_gap_pp": statistics.mean(gaps),
            "median_gap_pp": statistics.median(gaps),
            "max_gap_pp": max(gaps),
        },
        "projects": projects,
    }
