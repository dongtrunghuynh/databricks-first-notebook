# Databricks notebook source
trips = spark.read.table("samples.nyctaxi.trips")
display(trips)

# COMMAND ----------

trips_by_zip = trips.groupBy("pickup_zip").count().orderBy("count", ascending=False)
display(trips_by_zip)
