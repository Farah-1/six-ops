# six-ops-project/pricing.py
# الأسعار بالجنيه المصري (EGP) لكل ساعة تشغيل

PRICES = {
    "cpu_per_core_hour": 2.50,
    "mem_per_gb_hour": 0.65,
    "storage_per_gb_hour": 0.005,
    "pod_unit_hour": 0.25
}

def calculate_cost(usage_amount, resource_type):
    return usage_amount * PRICES.get(resource_type, 0)
