from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Инициализируем таблицу 15x30 пустыми строками
table_data = [['' for _ in range(30)] for _ in range(15)]


@app.route('/')
def index():
    return render_template('index.html', table_data=table_data)


@app.route('/update_cell', methods=['POST'])
def update_cell():
    try:
        data = request.get_json()
        row = int(data['row'])
        col = int(data['col'])
        value = data['value']

        # Проверяем границы таблицы
        if 0 <= row < 15 and 0 <= col < 30:
            table_data[row][col] = value
            return jsonify({'status': 'success'})
        else:
            return jsonify({'status': 'error', 'message': 'Invalid cell coordinates'})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})


@app.route('/clear_table', methods=['POST'])
def clear_table():
    try:
        # Очищаем всю таблицу
        for i in range(15):
            for j in range(30):
                table_data[i][j] = ''
        return jsonify({'status': 'success'})
    
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})


if __name__ == '__main__':
    app.run(debug=True)
