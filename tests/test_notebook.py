"""Static and fake-object checks. They do NOT run the notebook on Databricks."""
from pathlib import Path

SOURCE = (Path(__file__).parent.parent / "first_notebook.py").read_text(encoding="utf-8")


class Frame:
    def __init__(self, steps):
        self.steps = steps

    def groupBy(self, column):
        return Frame(self.steps + [("groupBy", column)])

    def count(self):
        return Frame(self.steps + [("count",)])

    def orderBy(self, column, ascending=True):
        return Frame(self.steps + [("orderBy", column, ascending)])


class Spark:
    @property
    def read(self):
        return self

    def table(self, name):
        return Frame([("table", name)])


def test_notebook_reads_the_sample_table_and_counts_trips_per_zip():
    shown = []
    exec(compile(SOURCE, "first_notebook.py", "exec"), {"spark": Spark(), "display": shown.append})
    assert [f.steps for f in shown] == [
        [("table", "samples.nyctaxi.trips")],
        [("table", "samples.nyctaxi.trips"), ("groupBy", "pickup_zip"), ("count",), ("orderBy", "count", False)],
    ]


def test_source_has_two_cells():
    assert SOURCE.startswith("# Databricks notebook source\n")
    assert SOURCE.count("# COMMAND ----------") == 1
