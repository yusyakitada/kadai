from django.db import models # Djangoのモデル機能をインポート

import pandas as pd

from django_pandas.io import read_frame


class Todo(models.Model):

    title = models.CharField(max_length=30)


    memo = models.TextField(null=True, blank=True)


    completed = models.BooleanField(default=False)


    created = models.DateTimeField(auto_now_add=True)


    updated = models.DateTimeField(auto_now=True)


    def __str__(self):

        return self.title


    class Meta:

        ordering = ['-created']
        



    @classmethod
    def get_completion_stats(cls):
        """完了済みおよび未完了のタスク数を集計して返します"""


        todos = cls.objects.all()


        completed = todos.filter(completed=True).count()


        not_completed = todos.filter(completed=False).count()


        total = completed + not_completed



        if total > 0:
            completion_rate = round((completed / total) * 100, 2)
        else:
            completion_rate = 0


        return {
            'completed': completed, # 完了済みタスク数
            'not_completed': not_completed, # 未完了タスク数
            'total': total, # 総タスク数
            'completion_rate': completion_rate # 完了率
        }

    @classmethod
    def get_todos_dataframe(cls):
        """ToDo データを Pandas の DataFrame に変換します"""


        todos = cls.objects.all()
        



        return read_frame(todos)
