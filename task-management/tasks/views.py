from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm
from tasks.models import Employee,Task,TaskDetail
from datetime import date
from django.db.models import Q, Count, Max, Min, Avg

# Create your views here.

def manager_dashboard(request):
    type = request.GET.get('type', 'all')

    # getting task count
    # total_task = tasks.count()
    # completed_task = Task.objects.filter(status="COMPLETED").count()
    # in_progress_task = Task.objects.filter(status="IN_PROGRESS").count()
    # pending_task = Task.objects.filter(status="PENDING").count()

    counts = Task.objects.aggregate(
        total=Count('id'),
        completed=Count('id', filter=Q(status='COMPLETED')),
        in_progress=Count('id', filter=Q(status='IN_PROGRESS')),
        pending=Count('id', filter=Q(status='PENDING')),
    )

    # Retriving task data

    base_query = Task.objects.select_related('details').prefetch_related('assigned_to')

    if type == 'completed':
        tasks = base_query.filter(status='COMPLETED')
    elif type == 'in-progress':
        tasks = base_query.filter(status='IN_PROGRESS')
    elif type == 'pending':
        tasks = base_query.filter(status='PENDING')
    elif type == 'all':
        tasks = base_query.all()

    context = {
        'tasks': tasks,
        'counts': counts
    }
    return render(request, "dashboard/manager-dashboard.html", context)

def user_dashboard(request):
    return render(request, "dashboard/user_dashboard.html")

def test(request):
    context = {
        "names": ["Jihad"]
    }
    return render(request, 'test.html', context)

def create_task(request):
    employees = Employee.objects.all()
    form = TaskModelForm()  # For GET

    if request.method == "POST":
        form = TaskModelForm(request.POST)
        if(form.is_valid()):

            """ For Model Form Data"""
            form.save()

            return render(request, 'task_form.html', {"form": form, "message": "task added successfully"})

            ''' For Django Form Data'''
            # data = form.cleaned_data
            # title = data.get('title')
            # description = data.get('description')
            # due_date = data.get('due_date')
            # assigned_to = data.get('assigned_to')

            # task = Task.objects.create(title=title,description=description, due_date=due_date)
            # # Assign employee to tasks
            # for emp_id in assigned_to:
            #     employee = Employee.objects.get(id=emp_id)
            #     task.assigned_to.add(employee)
            
            # return HttpResponse("Task Added successfully")
    
    context = {"form": form}
    return render(request,"task_form.html",context)

def view_task(request):
    # retrive all data from tasks model
    # tasks = Task.objects.all()
    # # retrive a specific task
    # task_3 = Task.objects.get(id=1)

    # Fetch the first task
    """ Show the tasks that are completed"""
    # tasks = Task.objects.filter(status="COMPLETED")

    """ Show the task which due date is today"""
    # tasks = Task.objects.filter(due_date=date.today())

    """ Show the task whose priority is not Low """
    # tasks = TaskDetail.objects.exclude(priority="L")

    """ Show all the tasks that contain paper"""
    tasks = Task.objects.filter(title__icontains="loss")

    return render(request, "show_task.html", {"tasks": tasks})
    # return render(request, "show_task.html", {"tasks": tasks, "task3": task_3, "first_task": first_task})