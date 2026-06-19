import sys
import os
import json
import datetime
# إضافة المجلد الرئيسي للمشروع إلى مسار البايثون
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from AI.ai_service import get_ai_recommendation
from pricing import PRICES
import requests
# ... باقي الكود كما هو
# 1. جلب البيانات من Prometheus
def get_memory_usage(pod_name_prefix):
    # استخدام regex في الكويري عشان يلقط الـ pod حتى لو كان اسمه فيه suffix عشوائي
    query = f'container_memory_working_set_bytes{{pod=~"{pod_name_prefix}.*"}}'
    response = requests.get('http://localhost:9091/api/v1/query', params={'query': query})
    data = response.json()
    
    # فحص الأخطاء قبل الوصول للـ index
    if 'data' in data and 'result' in data['data'] and len(data['data']['result']) > 0:
        return float(data['data']['result'][0]['value'][1])
    else:
        # لو دخلنا هنا، يبقى الكويري صح بس مفيش داتا لسه
        print(f"Error: No metrics found for pod starting with '{pod_name_prefix}'.")
        print("Make sure the pod is running and Prometheus has scraped it.")
        return 0.0
import json
import datetime
import os  # أضيفي هذه المكتبة في الأعلى

def generate_and_log(service_name, current_val, recommended_val, saving_val):
    # 1. التأكد من وجود المجلد
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)  # ينشئ المجلد تلقائياً إذا لم يكن موجوداً
    
    data = {
        "timestamp": datetime.datetime.now().isoformat(),
        "service_name": service_name,
        "namespace": "default",
        "current_value": current_val,
        "recommended_value": recommended_val,
        "potential_saving": saving_val,
        "status": "pending"
    }
    
    # 2. الكتابة في الملف
    log_file = os.path.join(log_dir, "optimization_log.json")
    with open(log_file, "w") as f:
        json.dump(data, f, indent=4)
        
    return data
# 2. الحسابات
# 1. تعريف سياسات التحسين كنسب (بدون أرقام ثابتة)
SAFETY_MARGIN = 1.25  # هامش أمان 25% فوق الاستهلاك الفعلي
MIN_MEMORY = 0.5      # الحد الأدنى المسموح به (لا يقل عن 512MB مثلاً)

import subprocess
import json

import subprocess

def get_pod_name_by_label(label_selector):
    # بدلاً من اسم ثابت، ابحثي عن أي Pod يحمل label معين
    cmd = f"kubectl get pods -l {label_selector} -o jsonpath='{{.items[0].metadata.name}}'"
    try:
        pod_name = subprocess.check_output(cmd, shell=True).decode('utf-8').strip()
        return pod_name
    except:
        return None

# في الكود الرئيسي:
# ابحثي عن الـ Pod بناءً على الـ label الخاص بفريقك (مثلاً: app=memory-heavy)
my_pod = get_pod_name_by_label("app=memory-heavy")
def get_current_memory_request(pod_name):
    # أمر بسيط لجلب قيمة الـ memory request من الـ K8s
    cmd = f"kubectl get pod {pod_name} -o jsonpath='{{.spec.containers[0].resources.requests.memory}}'"
    result = subprocess.check_output(cmd, shell=True).decode('utf-8')
    
    # تحويل القيمة (مثلاً "2Gi") إلى رقم (2.0)
    if 'Gi' in result:
        return float(result.replace('Gi', ''))
    elif 'Mi' in result:
        return float(result.replace('Mi', '')) / 1024
    return 2.0 # قيمة افتراضية في حال فشل الجلب
if my_pod:
    current_request_gb = get_current_memory_request(my_pod)
    # أكملي باقي الكود...
else:
    print("خطأ: لم يتم العثور على أي Pod مطابق للبحث!")
# وبعدها تكملة الكود الخاص بك:
actual_usage_gb = get_memory_usage("memory-heavy-pod") / (1024**3)
# ... وباقي الحسابات

# 3. حساب القيمة الموصى بها ديناميكياً
# هنا نعتمد على المعادلة وليس على رقم ثابت
recommended_gb = max(MIN_MEMORY, actual_usage_gb * SAFETY_MARGIN)

# 4. تحويل القيم إلى صيغة قابلة للقراءة (Gi)
# نستخدم round لتقريب الأرقام لضمان شكل احترافي في الـ YAML
current_val_str = f"{round(current_request_gb, 2)}Gi"
recommended_val_str = f"{round(recommended_gb, 2)}Gi"

# 5. التوفير المتوقع
wasted_mem = current_request_gb - actual_usage_gb
savings = wasted_mem * PRICES["mem_per_gb_hour"]
savings_str = f"{round(savings, 2)} EGP/hour"

# الآن يمكنك تمرير المتغيرات للدالة
generate_and_log("memory-heavy-pod", current_val_str, recommended_val_str, savings_str)
