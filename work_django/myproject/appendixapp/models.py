# Djangoのデータベースモデルを使うためのモジュール
from django.db import models

# データベースのテーブルに相当するモデルの定義
class Sample(models.Model):
    # 名前を保存するフィールド（文字列型、最大100文字）
    name = models.CharField(max_length=100)