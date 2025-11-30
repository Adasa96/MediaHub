from django import forms
from .models import MediaAsset

class MediaAssetForm(forms.ModelForm):
    # Maximum file size: 100MB (Cloudinary free tier limit)
    MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB in bytes
    
    class Meta:
        model = MediaAsset
        fields = ('title','description','category','media_file','is_public')

        widgets = {
            'title' : forms.TextInput(attrs={
                'class' : 'form-control'
            }),
            'description' : forms.Textarea(attrs={
                'class' : 'form-control',
                'rows' : 3
            }),
            'category' : forms.Select(attrs={
                'class' : 'form-control'
            }),
            'is_public' : forms.CheckboxInput(attrs={
                'class' : 'form-check-input'
            })
        }
    
    def clean_media_file(self):
        media_file = self.cleaned_data.get('media_file')
        if media_file:
            if media_file.size > self.MAX_FILE_SIZE:
                file_size_mb = media_file.size / (1024 * 1024)
                raise forms.ValidationError(
                    f'File size ({file_size_mb:.1f}MB) exceeds the 100MB limit. '
                    'Please compress your video or use a smaller file.'
                )
        return media_file