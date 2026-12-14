
import os
import threading
import webbrowser

import Sort
from flask import Flask, request, jsonify, send_from_directory


app = Flask(__name__)


sort_functions = {
    "insertSort": Sort.insertSort,
    "selectSort": Sort.selectSort,
    "mergeSort": lambda arr: Sort.mergeSort(arr, 0, len(arr) - 1),
    "bubbleSort": Sort.bubbleSort
}
sort_algorithm_labels = {
    "insertSort": "插入排序",
    "selectSort": "选择排序",
    "mergeSort": "归并排序",
    "bubbleSort": "冒泡排序"
}

@app.route("/")
def index():
    return send_from_directory(app.root_path, "index.html")

@app.route('/api/sort/algorithms', methods=['GET'])
def get_sort_algorithms():
    return jsonify({
        "algorithms": [
            {"id": name, "label": sort_algorithm_labels.get(name, name)}
            for name in sort_functions
        ]
    })

@app.route('/api/sort/steps', methods=['POST'])
def get_sort_steps():
    try:
        # 1. 解析客户端发送的 JSON 数据
        if not request.is_json:
            return jsonify({"error": "请求头必须包含 Content-Type: application/json"}), 400
            
        data = request.get_json()
        
        # 2. 提取参数（假设前端发送了数组和排序算法类型）
        array_data = data.get('values')
        algo_type = data.get('algorithm')
        
        if not array_data or not isinstance(array_data, list):
            return jsonify({"error": "缺少有效的 'values' 参数或格式不是列表"}), 400

        if not algo_type or algo_type not in sort_functions:
            return jsonify({"error": "缺少有效的 'algorithm' 参数或算法类型不支持"}), 400


        # 4. 返回 JSON 响应
        response = {
            "snapshots": sort_functions[algo_type](array_data)
        }
        return jsonify(response), 200

    except Exception as e:
        # 异常捕获并返回 500 错误
        return jsonify({"error": f"服务器内部错误: {str(e)}"}), 500

if __name__ == '__main__':
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        threading.Timer(1, lambda: webbrowser.open("http://127.0.0.1:5000/")).start()
    app.run(host='0.0.0.0', port=5000, debug=True)