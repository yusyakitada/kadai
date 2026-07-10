from . import models
import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from django.shortcuts import render
from django.views import View

from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView)
from django.utils.timezone import localtime
from django.urls import reverse_lazy
from .forms import TodoForm

from django.contrib.messages.views import SuccessMessageMixin

from django.contrib.auth.mixins import (
    LoginRequiredMixin, PermissionRequiredMixin)




class TodoListView(LoginRequiredMixin, ListView):

    model = models.Todo

    template_name = 'todoapp/todo_list.html'

    context_object_name = 'todos'
    paginate_by = 2




class TodoDetailView(LoginRequiredMixin, DetailView):

    model = models.Todo

    template_name = 'todoapp/todo_detail.html'

    context_object_name = 'todo'






class TodoCreateView(SuccessMessageMixin, LoginRequiredMixin, 
                    PermissionRequiredMixin, CreateView):

    model = models.Todo

    template_name = 'todoapp/todo_create.html'

    form_class = TodoForm

    success_url = reverse_lazy('todo_list')

    success_message = 'ToDoが「登録」されました。'

    permission_required = 'todoapp.add_todo'






class TodoUpdateView(SuccessMessageMixin, LoginRequiredMixin, 
                    PermissionRequiredMixin, UpdateView):

    model = models.Todo

    template_name = 'todoapp/todo_update.html'

    form_class = TodoForm

    success_url = reverse_lazy('todo_list')

    success_message = 'ToDoが「更新」されました。'

    permission_required = 'todoapp.change_todo'
    

    def form_valid(self, form):

        todo = form.save()

        print(f"タイトル：'{todo.title}' 更新時間：{localtime(todo.updated)}")

        return super().form_valid(form)






class TodoDeleteView(SuccessMessageMixin, LoginRequiredMixin, 
                    PermissionRequiredMixin, DeleteView):

    model = models.Todo

    template_name = 'todoapp/todo_confirm_delete.html'

    success_url = reverse_lazy('todo_list')

    success_message = 'ToDoが「削除」されました。'

    permission_required = 'todoapp.delete_todo'







class TodoAnalyticsView(LoginRequiredMixin, View):

    template_name = 'todoapp/todo_analytics.html'


    def get(self, request, *args, **kwargs):        


        stats = models.Todo.get_completion_stats()



        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))



        labels = ['Completed', 'Incomplete'] 

        sizes = [stats['completed'], stats['not_completed']]

        colors = ['#66FF99', '#FF3399']



        ax1.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)

        ax1.axis('equal')

        ax1.set_title('Task Completion Rate') 
        


        df = models.Todo.get_todos_dataframe()

        if not df.empty:



            df['created_date'] = df['created'].dt.date



            daily_counts = df.groupby('created_date').size()
            

            recent_counts = daily_counts.tail(7)
            

            ax2.set_ylim(0, 5)


            recent_counts.plot(kind='bar', ax=ax2, color='#4e73df')


            plt.xticks(rotation=20)
            

            ax2.set_title('Recent Task Creation')
            ax2.set_ylabel('Number of Tasks')
            ax2.set_xlabel('Creation Date')
                    


        buffer = io.BytesIO()

        plt.tight_layout()

        plt.savefig(buffer, format='png')

        buffer.seek(0)

        image_png = buffer.getvalue()

        buffer.close()
        


        graph = base64.b64encode(image_png).decode('utf-8')
        


        context = {
            'stats': stats,
            'graph': graph, 
        }
        return render(request, self.template_name, context)