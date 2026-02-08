from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_video():
    data = request.json
    input_file = data.get('input')
    output_file = data.get('output')
    options = data.get('options', '')

    if not input_file or not output_file:
        return jsonify({"error": "Missing input or output file paths"}), 400

    # The -y flag automatically overwrites existing files to prevent n8n from hanging
    command = f'ffmpeg -y -i "{input_file}" {options} "{output_file}"'

    try:
        # shell=True allows us to pass the raw options string directly
        process = subprocess.run(command, shell=True, capture_output=True, text=True)

        if process.returncode != 0:
            return jsonify({
                "status": "error",
                "ffmpeg_error": process.stderr,
                "executed_command": command
            }), 400

        return jsonify({
            "status": "success",
            "message": "Command was executed successfully",
            "output_path": output_file
        }), 200

    except Exception as e:
        return jsonify({"status": "exception", "error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)