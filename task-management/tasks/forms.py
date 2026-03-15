from django import forms
from tasks.models import Task

# Django Form
class TaskForm(forms.Form):
    title = forms.CharField(max_length=250,label="Task title")
    description = forms.CharField(widget=forms.Textarea,label="Text description")
    due_date = forms.DateField(widget=forms.SelectDateWidget)
    assigned_to = forms.MultipleChoiceField(widget=forms.CheckboxSelectMultiple, choices=[])

    def __init__(self, *args, **kwargs):
        # print(args, kwargs)
        employees = kwargs.pop("employees",[])
        super().__init__(*args, **kwargs)
        self.fields['assigned_to'].choices = [(emp.id, emp.name) for emp in employees]

class StyledForMixin:
    """ Mixing to apply style to form fiend """
    default_classes = "border border-gray-500 w-full rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500"
    def apply_styled_widgets(self):
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput):
                field.widget.attrs.update({
                    'class': self.default_classes,
                    'placeholder': f"Enter {field.label.lower()}"
                })
            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({
                    'class': self.default_classes,
                    'placeholder': f"Enter {field.label.lower()}"
                })
            elif isinstance(field.widget, forms.SelectDateWidget):
                field.widget.attrs.update({
                    'class': "border border-gray-500 rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500"
                })
            elif isinstance(field.widget, forms.CheckboxSelectMultiple):
                field.widget.attrs.update({
                    'class': "space-y-2"
                })
            else:
                field.widget.attrs.update({
                    'class': self.default_classes
                })


# Django Model Form
class TaskModelForm(StyledForMixin, forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'assigned_to']
        widget = {
            'due_date': forms.SelectDateWidget,
            'assigned_to': forms.CheckboxSelectMultiple
        }

        # exclude = ['project', 'is_completed', 'created_at', 'updated_at']
        ''' Manual Widget '''
        # widgets = {
        #     'title': forms.TextInput(attrs={
        #         'class': "border border-gray-500 w-full rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500",
        #         'placeholder': "Enter task title"
        #     }),
        #     'description': forms.Textarea(attrs={
        #         'class': "border border-gray-500 w-full rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500",
        #         'placeholder': "Described task details..."
        #     }),
        #     'due_date': forms.SelectDateWidget(attrs={
        #         'class': "border border-gray-500 rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500"
        #     }),
        #     'assigned_to': forms.CheckboxSelectMultiple(attrs={
        #         'class': "space-y-2",
        #     })
        # }
    
    ''' Widget Using Mixing'''
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_styled_widgets()