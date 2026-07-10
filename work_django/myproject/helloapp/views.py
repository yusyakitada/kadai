from django.http import HttpResponse
def show_hello(request):
    html_content = """
        <!DOCTYPE html>
        <html lang="ja">
        <head>
            <meta charset="UTF-8">
            <title>Hello Django</title>
        </head>
        <body>
            <p>ハロー、Django！</p>
            <a href="/menu/">メニューに戻る</a>
        </body>
        </html>
        """
    return HttpResponse(html_content)