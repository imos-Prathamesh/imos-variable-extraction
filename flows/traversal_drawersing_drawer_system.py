# Source : flows/traversal_drawersing_drawer_system.py
# Analogy: Flow entry point — articles.NAME -> DRAWERSING.NAME (FRONTTYPE=0) -> DRAWER -> $ -> IMOS -> raw -> DR_FRONT + DR_MAIN + DR_PART.
"""DRAWERSING_DRAWER_SYSTEM flow:
   articles.NAME -> DRAWERSING.NAME
   -> WHERE DRAWERSING.FRONTTYPE=0 -> DRAWER
   -> $ -> IMOS -> raw -> DR_FRONT.NAME (SET_FRONT=1 gated: THKSTR/PART_INFO/PART_DEF/CONNSIT_PULL*)
                 + DR_MAIN.NAME (TYPE=3 gated: DR_X/DR_Z; ungated: DRDS_BEFR/DRDS_TEFR,
                   IGNORE_DRDSTOSH->DRDS_TOSH, IGNORE_DRDSBOSH->DRDS_BOSH, DRMANINFO, CONNSIT_SLIDE)
                 + DR_PART.NAME (SET_BOTTOM=1 gated: INFO_BOT/THK_BOT; SET_FRONT=1 gated: INFO_FRONT/THK_FRONT;
                   PART_BACK not-empty gated: INFO_BACK/THK_BACK; ungated: PART_BOT/PART_FRONT/PART_BACK -> KMS)"""
from __future__ import annotations

from core.db import query, normalize
from core.traversal_base import BaseTraversal, ExtractionResult
from flows.traversal_mixins import AnglprimMixin, ConnectionTreeMixin, DescType29Mixin


class TraversalDrawersingDrawerSystem(DescType29Mixin, AnglprimMixin, ConnectionTreeMixin, BaseTraversal):

    def run(self) -> ExtractionResult:
        rows = query(
            "SELECT ds.[DRAWER] "
            "FROM dbo.articles a "
            "JOIN dbo.[DRAWERSING] ds "
            "  ON ds.NAME = a.NAME COLLATE Latin1_General_CI_AS "
            "WHERE a.NAME = ? "
            "  AND NULLIF(LTRIM(RTRIM(a.INORDER)), N'') IS NULL "
            "  AND NULLIF(LTRIM(RTRIM(ds.INORDER)), N'') IS NULL "
            "  AND ds.FRONTTYPE = 0",
            (self.article,)
        )
        for row in rows:
            path = [f"DRAWERSING({self.article})"]
            drawer = normalize(row.get("DRAWER"))
            if drawer:
                self._resolve_then_type29(drawer, path + [f"DRAWERSING.DRAWER={drawer}"],
                                           self._drawer_system_branch)
        return self.result

    def _drawer_system_branch(self, value: str, path: list[str]) -> None:
        self._dr_front_branch_drawer_system(value, path)


def extract_drawersing_drawer_system(article: str, max_depth: int = 40) -> ExtractionResult:
    return TraversalDrawersingDrawerSystem(article, max_depth).run()


FLOW_NAME = "DRAWERSING_DRAWER_SYSTEM"
extract = extract_drawersing_drawer_system


def extract_all_drawersing_drawer_system(max_depth: int = 40) -> list[ExtractionResult]:
    from core.db import query as _query
    rows = _query(
        "SELECT DISTINCT NAME FROM dbo.articles "
        "WHERE NULLIF(LTRIM(RTRIM(INORDER)), N'') IS NULL ORDER BY NAME"
    )
    results = []
    for row in rows:
        name = normalize(row["NAME"])
        if name:
            print(f"  Extracting: {name}")
            results.append(extract_drawersing_drawer_system(name, max_depth))
    return results


extract_all = extract_all_drawersing_drawer_system