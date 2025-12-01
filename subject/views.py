import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Subject

# GET /subjects/
def list_subjects(request):
    if request.method == 'GET':
        subjects = list(Subject.objects.values())
        return JsonResponse(subjects, safe=False)
    
# GET /subjects/<id>/ → obtener uno
def get_subject(request, id):
    if request.method == 'GET':
        try:
            subject = Subject.objects.values().get(id=id)
            return JsonResponse(subject)
        except Subject.DoesNotExist:
            return JsonResponse({'error': 'Subject not found'}, status=404)
        

@csrf_exempt
def create_subject(request):
    # POST /subjects/ → crear
    if request.method == 'POST':
        body = json.loads(request.body.decode('utf-8'))

        subject = Subject.objects.create(
            name=body.get('name'),
            isAprobado=body.get('isAprobado', False),
            isFinalAprobado=body.get('isFinalAprobado', False),
            cuandoVence=body.get('cuandoVence'),
            isCorrelativasAprobadas=body.get('isCorrelativasAprobadas', False),
        )

        return JsonResponse({'id': subject.id}, status=201)
    


@csrf_exempt
def delete_subject(request, id):
    # DELETE /subjects/<id>/ → borrar
    if request.method == 'DELETE':
        try:
            subject = Subject.objects.get(id=id)
        except Subject.DoesNotExist:
            return JsonResponse({'error': 'Subject not found'}, status=404)

        subject.delete()
        return JsonResponse({'message': 'Subject deleted'}, status=204)
    
@csrf_exempt
def update_isAprobado(request, id):
    if request.method == 'PUT':
        try:
            subject = Subject.objects.get(id=id)
        except Subject.DoesNotExist:
            return JsonResponse({'error': 'Subject not found'}, status=404)

        body = json.loads(request.body.decode('utf-8'))
        subject.isAprobado = body.get('isAprobado', subject.isAprobado)
        subject.save()

        return JsonResponse({'message': 'isAprobado actualizado'})
    

@csrf_exempt
def update_isFinalAprobado(request, id):
    if request.method == 'PUT':
        try:
            subject = Subject.objects.get(id=id)
        except Subject.DoesNotExist:
            return JsonResponse({'error': 'Subject not found'}, status=404)

        body = json.loads(request.body.decode('utf-8'))
        subject.isFinalAprobado = body.get('isFinalAprobado', subject.isFinalAprobado)
        subject.save()

        return JsonResponse({'message': 'isFinalAprobado actualizado'})
    


@csrf_exempt
def update_cuandoVence(request, id):
    if request.method == 'PUT':
        try:
            subject = Subject.objects.get(id=id)
        except Subject.DoesNotExist:
            return JsonResponse({'error': 'Subject not found'}, status=404)

        body = json.loads(request.body.decode('utf-8'))
        subject.cuandoVence = body.get('cuandoVence', subject.cuandoVence)
        subject.save()

        return JsonResponse({'message': 'cuandoVence actualizado'})


@csrf_exempt
def update_isCorrelativasAprobadas(request, id):
    if request.method == 'PUT':
        try:
            subject = Subject.objects.get(id=id)
        except Subject.DoesNotExist:
            return JsonResponse({'error': 'Subject not found'}, status=404)

        body = json.loads(request.body.decode('utf-8'))
        subject.isCorrelativasAprobadas = body.get(
            'isCorrelativasAprobadas',
            subject.isCorrelativasAprobadas
        )
        subject.save()

        return JsonResponse({'message': 'isCorrelativasAprobadas actualizado'})