from django.views.generic import ListView
from fitas.models import Fitas
from django.conf import settings
from django.shortcuts import render
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

import logging

logger = logging.getLogger(__name__)

class ConsultaFitas(ListView):
    def get(self, request):

        context = {

        }
        return render(request, template_name="fitas/consulta_fitas.html", context=context)