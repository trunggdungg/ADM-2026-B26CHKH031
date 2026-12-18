import csv
from common import ROOT, spark_session
from pyspark.sql import functions as F

spark = spark_session("Lab1-E2-Query")
try:
    df = spark.read.csv(str(ROOT / "data/raw/hour.csv"),
                        header=True, inferSchema=True)
    result = (df.filter(F.col("workingday") == 1)
                .groupBy("hr")
                .agg(F.round(F.avg("cnt"), 2).alias("avg_cnt"),
                     F.count("*").alias("n_rows"))
                .orderBy("hr"))
    result.show(24, truncate=False)

    print("Top 5 hours by average demand on working days:")
    result.orderBy(F.col("avg_cnt").desc()).limit(5).show()

    rows = result.collect()
    out = ROOT / "reports/lab1/e2_workingday_avg_cnt_by_hour.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["hr", "avg_cnt", "n_rows"])
        for r in rows:
            w.writerow([r["hr"], r["avg_cnt"], r["n_rows"]])
    print("Saved:", out)
finally:
    spark.stop()
