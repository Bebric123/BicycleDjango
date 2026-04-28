from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, View
from .models import *
from django.db.models import Sum
from .forms import ComponentForm, LoginForm, UserRoleForm
from django.contrib import messages
from django.urls import reverse_lazy
from django.shortcuts import render, redirect


ROLES_CAN_CREATE = ['Администратор']
ROLES_CAN_UPDATE = ['Администратор', 'Менеджер']


class RoleReuiredMixin:
    allowed_roles = []

    def dispatch(self, request, *args, **kwargs):
        if 'user_id' not in request.session:
            messages.error(request, 'Login in system')
            return redirect('login')
        role = request.session.get('role_name', '')
        if role not in self.allowed_roles:
            messages.error(
                request,
                f'You not have permisions. Your role - {role}'
            )
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    

class LoginView(View):
    template_name = 'login.html'

    def get(self, request):
        if 'user_id' in request.session:
            return redirect('home')
        return render(request, self.template_name, {'form': LoginForm()})
    
    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            login = form.cleaned_data['login']
            password = form.cleaned_data['password']
            try:
                user = Users.objects.select_related('role').get(login=login)
                request.session['user_id'] = user.id
                request.session['role_name'] = user.role.name_role if user.role else ""
                messages.success(request, 'You login!')
            except Users.DoesNotExist:
                messages.error(request, 'Incorrect login or password')
            return render(request, self.template_name, {'form': form})
        

class LogoutView(View):
    def get(self, request):
        request.session.flush()
        messages.success(request, 'You logout')
        return redirect('login')


class ComponentsListView(ListView):
    model = Components
    template_name = 'components_list'
    context_object_name = 'components'


class ComponentsCreateView(RoleReuiredMixin, CreateView):
    allowed_roles = ROLES_CAN_CREATE
    model = Components
    template_name = 'create_component.html'
    context_object_name = 'components'
    form_class = ComponentForm
    success_url = reverse_lazy('home')

    def form_invalid(self, form):
        messages.error(self.request, 'Создание закончилось ошибкой')
        return super().form_invalid(form)
    
    def form_valid(self, form):
        messages.success(self.request, 'Создание компонента прошло успешно')
        return super().form_valid(form)
    

class ComponentsUpdateView(RoleReuiredMixin, UpdateView):
    allowed_roles = ROLES_CAN_UPDATE
    model = Components
    template_name = 'update_component.html'
    context_object_name = 'components'
    form_class = ComponentForm
    success_url = reverse_lazy('home')

    def form_invalid(self, form):
        messages.error(self.request, 'Обновление закончилось ошибкой')
        return super().form_invalid(form)
    
    def form_valid(self, form):
        messages.success(self.request, 'Обновление компонента прошло успешно')
        return super().form_valid(form)
    

class SupplierListView(ListView):
    model = Components
    template_name = 'supplier_components.html'
    context_object_name = 'components'

    def get_queryset(self):
        return ComponentSuppliers.objects.filter(compl_id=self.kwargs['pk'])
    

class ProdcutListView(ListView):
    model = Components
    template_name = 'product_components.html'
    context_object_name = 'components'

    def get_queryset(self):
        return ComponentProducts.objects.filter(compl_id=self.kwargs['pk'])
    

def calculate(product_type_id:int, component_type_id:int, qty_component:int, param1:float, param2:float):
    try:
        if qty_component <= 0 or param1 <= 0 or param2 <= 0:
            return -1
        
        type_product = ProductType.objects.get(id=product_type_id)
        type_component= ComponentType.objects.get(id=component_type_id)

        coeff_product = type_product.coeff_product
        percent_lost = type_component.percent_lost

        if coeff_product <= 0 or percent_lost <= 0:
            return -1

        qty = param1 * param2 * coeff_product
        with_lost = qty / (1 - percent_lost / 100)
        result = qty_component / with_lost
        return int(result)
    except:
        return -1
    

class UserListView(ListView):
    model = Users
    template_name = 'user_list.html'
    context_object_name = 'components'


class UserUpdateView(RoleReuiredMixin, UpdateView):
    allowed_roles = ROLES_CAN_CREATE
    model = Users
    template_name = 'user_update.html'
    context_object_name = 'components'
    form_class = UserRoleForm
    success_url = reverse_lazy('user')

    def form_invalid(self, form):
        messages.error(self.request, 'Обновление закончилось ошибкой')
        return super().form_invalid(form)
    
    def form_valid(self, form):
        messages.success(self.request, 'Обновление компонента прошло успешно')
        return super().form_valid(form)
    