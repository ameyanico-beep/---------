from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 仮のユーザー情報（本当はデータベースに保存するけど、今はこれで！）
ID_OK = "yuka"
PW_OK = "1234"

@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        # 入力された内容をGET
        user_id = request.form.get("user_id")
        password = request.form.get("password")

        # 判定！
        if user_id == ID_OK and password == PW_OK:
            # 合ってたら「メイン画面」へ飛ばす！
            return "ログイン成功！お疲れ様です、夢香さん！"
        else:
            # 間違ってたらメッセージを準備
            error_massage = "IDかパスワードが違うで！"

    return render_template("login.html", error=error)

if __name__ == "__main__":
    app.run(debug=True)