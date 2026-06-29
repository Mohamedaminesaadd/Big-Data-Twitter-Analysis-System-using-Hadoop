                                 
from flask import Flask, jsonify
import subprocess

app = Flask(__name__)

@app.route("/result", methods=["GET"])
def get_result():
    cmd = "hdfs dfs -cat /output/part-00000"
    result = subprocess.check_output(cmd, shell=True).decode()

    data = []
    for line in result.strip().split("\n"):
        key, value = line.split()
        data.append({"key": key, "value": int(value)})

    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)







