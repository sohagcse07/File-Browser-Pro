import os
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.db.models import Q
from .models import UploadedFile, Folder
from .forms import FileUploadForm, FolderForm, RenameForm

def home(request):
    q = request.GET.get("q", "")
    folder_id = request.GET.get("folder", "")
    folders = Folder.objects.all().order_by("-created_at")
    files = UploadedFile.objects.all().order_by("-uploaded_at")

    if folder_id:
        files = files.filter(folder_id=folder_id)

    if q:
        files = files.filter(Q(file__icontains=q) | Q(display_name__icontains=q))

    if request.method == "POST":
        # upload handling
        files_uploaded = request.FILES.getlist("file")
        selected_folder = request.POST.get("folder")
        if files_uploaded:
            created = 0
            for f in files_uploaded:
                obj = UploadedFile(file=f)
                obj.display_name = os.path.basename(f.name)
                if selected_folder:
                    try:
                        obj.folder = Folder.objects.get(id=selected_folder)
                    except Folder.DoesNotExist:
                        obj.folder = None
                obj.save()
                created += 1
            messages.success(request, f"{created} file(s) uploaded.")
            return redirect(reverse("home"))

    upload_form = FileUploadForm()
    folder_form = FolderForm()
    context = {
        "files": files,
        "folders": folders,
        "upload_form": upload_form,
        "folder_form": folder_form,
        "q": q,
        "selected_folder": folder_id,
    }
    return render(request, "home/home.html", context)


def create_folder(request):
    if request.method == "POST":
        form = FolderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Folder created.")
    return redirect("home")


def delete_file(request, pk):
    if request.method == "POST":
        obj = get_object_or_404(UploadedFile, pk=pk)
        # delete file from disk/storage
        try:
            obj.file.delete(save=False)
        except:
            pass
        obj.delete()
        messages.success(request, "File deleted.")
    return redirect("home")


def rename_file(request, pk):
    obj = get_object_or_404(UploadedFile, pk=pk)
    if request.method == "POST":
        form = RenameForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "File updated.")
            return redirect("home")
    else:
        form = RenameForm(instance=obj)
    return render(request, "home/rename.html", {"form": form, "obj": obj})
