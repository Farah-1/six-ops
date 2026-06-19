from flask import Flask, request
import subprocess
app = Flask(__name__)

@app.route('/run-ansible', methods=['POST'])
def run_ansible():
    subprocess.run(["ansible-playbook", "/home/farah/six-ops-project/ansible/optimize_memory.yml"])
    return "Ansible executed!", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
