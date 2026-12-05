import pytest
from pyspark.sql import SparkSession

from src.payments import get_failed_payments


@pytest.fixture(scope="module")
def spark():
    session = (
        SparkSession.builder.master("local[1]")
        .appName("payments-tests")
        .getOrCreate()
    )
    yield session
    session.stop()


def test_get_failed_payments_returns_only_failed_rows(spark):
    payments = spark.range(3).selectExpr(
        "CAST(id + 1 AS STRING) AS payment_id",
        "CASE WHEN id = 1 THEN 'PAID' ELSE 'FAILED' END AS status",
    )

    failed_payments = get_failed_payments(payments)

    assert [row.payment_id for row in failed_payments.collect()] == ["1", "3"]
