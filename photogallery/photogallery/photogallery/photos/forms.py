from django import forms
from .models import Photo

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['title', 'description', 'image', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class':'form-input', 'placeholder':'Title'}),
            'description': forms.Textarea(attrs={'rows':3, 'placeholder':'Description'}),
            'tags': forms.TextInput(attrs={'placeholder':'Comma-separated tags'}),
        }

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image:
            if image.size > 5*1024*1024:
                raise forms.ValidationError("Image size > 5MB not allowed")
            if not image.content_type in ['image/jpeg','image/png','image/gif']:
                raise forms.ValidationError("Only JPEG, PNG, GIF allowed")
        return image
