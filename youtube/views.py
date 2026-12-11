from django.shortcuts import render,redirect
from django.contrib import messages
from.models import youtube
# Create your views here.
def media(request):
    if request.method=='POST':
        title=request.POST.get('title')
        image=request.FILES.get('image')
        video=request.FILES.get('video')
        audio=request.FILES.get('audio')
        youtube.objects.create(
            title=title,
            image=image,
            audio=audio,
            video=video
        )
    return render(request,'upload_media.html')

def display(request,id):
    try:
        obj=youtube.objects.get(id=id)
    except:
        messages.error(request,'The requested media item was not found.')
        return render(request,'display.html',{'obj1':None},status=404)
    
    messages.success(request,'media item loaded successfully:')
    return render(request,'display.html',{'obj1':obj})
    
def displaymulti(request):
    obj=youtube.objects.all()
    if obj.exists():
        messages.success(request,'media items loaded successfully.')
    else:
        messages.error(request,'No media items were found.')
    return render(request,'displaymulti.html',{'obj1':obj})

def update(request, id):
    obj=youtube.objects.get(id=id)

    if request.method == 'POST':
        obj.title = request.POST.get('title')

        if request.FILES.get('image'):
            obj.image = request.FILES.get('image')

        if request.FILES.get('audio'):
            obj.audio = request.FILES.get('audio')

        if request.FILES.get('video'):
            obj.video = request.FILES.get('video')

        obj.save()
        messages.success(request, 'Media updated successfully.')
        return redirect('display', id=obj.id)

    return render(request, 'display.html', {'obj1': obj})


def delete(request, id):
    obj=youtube.objects.get(id=id)
    obj.delete()
    messages.success(request, 'Media deleted successfully.')
    return redirect('displaymulti')
    