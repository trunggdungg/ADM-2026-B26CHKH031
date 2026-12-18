import json
import os
import sys
import time

import psutil
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

master = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 40000000
RUNS = 5
NUM_PARTITIONS = 8

os.environ.setdefault("SPARK_LOCAL_IP", "127.0.0.1")
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = (SparkSession.builder.appName("Lab1-E1")
         .master(master)
         .config("spark.sql.shuffle.partitions", "4")
         .config("spark.default.parallelism", "2")
         .config("spark.driver.memory", "2g")
         .config("spark.sql.session.timeZone", "UTC")
         .config("spark.ui.enabled", "false")
         .getOrCreate())
spark.sparkContext.setLogLevel("ERROR")


def workload():
    df = (spark.range(0, N, 1, NUM_PARTITIONS)
          .withColumn("g", F.col("id") % 100)
          .withColumn("x", F.sqrt(F.col("id")) * F.sin(F.col("id") / 1000.0)))
    rows = (df.groupBy("g")
              .agg(F.sum("x").alias("sx"), F.count("*").alias("n"))
              .orderBy("g")
              .collect())
    return sum(r["n"] for r in rows), len(rows)


try:
    in_parts = spark.range(0, N, 1, NUM_PARTITIONS).rdd.getNumPartitions()
    workload()
    times, cpus, rams = [], [], []
    for _ in range(RUNS):
        psutil.cpu_percent(interval=None)
        t0 = time.perf_counter()
        total, groups = workload()
        dt = time.perf_counter() - t0
        cpus.append(psutil.cpu_percent(interval=None))
        rams.append(psutil.virtual_memory().used / 2**30)
        times.append(dt)
        assert total == N and groups == 100
    result = {"master": master, "rows": N, "input_partitions": in_parts,
              "times_s": times, "cpu_pct": cpus, "ram_gb": rams}
    print("E1_RESULT " + json.dumps(result), flush=True)
finally:
    spark.stop()
