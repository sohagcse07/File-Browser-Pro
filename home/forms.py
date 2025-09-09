from django import forms
from .models import UploadedFile, Folder

class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class FileUploadForm(forms.ModelForm):
    class Meta:
        model = UploadedFile
        fields = ["file"]
        widgets = {
            "file": MultiFileInput(attrs={"multiple": True}),
        }

class FolderForm(forms.ModelForm):
    class Meta:
        model = Folder
        fields = ["name"]

class RenameForm(forms.ModelForm):
    class Meta:
        model = UploadedFile
        fields = ["display_name", "folder"]
        widgets = {
            "display_name": forms.TextInput(attrs={"class": "form-control"}),
            "folder": forms.Select(attrs={"class": "form-select"}),
        }
