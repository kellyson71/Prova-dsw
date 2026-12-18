from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import IntegrantesFormSet, ProjetoForm
from .models import Projeto


class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    context_object_name = "projetos"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ids = self.request.session.get("vistos", [])
        projetos = Projeto.objects.in_bulk(ids)
        context["vistos"] = [projetos[i] for i in ids if i in projetos]
        return context


class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/projeto_detail.html"

    def get(self, request, *args, **kwargs):
        resposta = super().get(request, *args, **kwargs)
        vistos = [i for i in request.session.get("vistos", []) if i != self.object.pk]
        request.session["vistos"] = [self.object.pk, *vistos][:3]
        return resposta


class SomenteAutorMixin(UserPassesTestMixin):
    def test_func(self):
        return self.get_object().autor == self.request.user


class IntegrantesMixin(LoginRequiredMixin):
    model = Projeto
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if "formset" not in context:
            context["formset"] = IntegrantesFormSet(instance=self.object)
        return context

    def form_valid(self, form):
        formset = IntegrantesFormSet(self.request.POST, instance=form.instance)
        if not formset.is_valid():
            return self.render_to_response(self.get_context_data(form=form, formset=formset))
        with transaction.atomic():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
        return redirect("projetos:detalhes", pk=self.object.pk)

    def form_invalid(self, form):
        formset = IntegrantesFormSet(self.request.POST, instance=self.object)
        formset.is_valid()
        return self.render_to_response(self.get_context_data(form=form, formset=formset))


class ProjetoCreateView(IntegrantesMixin, CreateView):
    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)


class ProjetoUpdateView(SomenteAutorMixin, IntegrantesMixin, UpdateView):
    pass


class ProjetoDeleteView(LoginRequiredMixin, SomenteAutorMixin, DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")
