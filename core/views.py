from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from .models import Ot, Mebel
from .forms import OtForm, MebelForm


class OtListView(View):
    def get(self, request):
        search = request.GET.get('q')

        if search:
            otlar = Ot.objects.filter(name__icontains=search)
        else:
            otlar = Ot.objects.all()

        return render(request, 'ot_list.html', {'otlar': otlar})
    
class OtCreateView(View):
    def get(self, request):
        form = OtForm()
        return render(request, 'ot_form.html', {'form': form})

    def post(self, request):
        form = OtForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('ot-list')

        return render(request, 'ot_form.html', {'form': form})
    
class OtDeleteView(View):
    def get(self, request, pk):
        ot = get_object_or_404(Ot, id=pk)
        ot.delete()
        return redirect('ot-list')

from django.views.generic import ListView

class MebelListView(ListView):
    model = Mebel
    template_name = 'mebel_list.html'
    context_object_name = 'mebellar'
    paginate_by = 3

class MebelCreateView(View):
    def get(self, request):
        form = MebelForm()
        return render(request, 'mebel_form.html', {'form': form})

    def post(self, request):
        form = MebelForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('mebel-list')

        return render(request, 'mebel_form.html', {'form': form})