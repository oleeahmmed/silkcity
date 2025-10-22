from django import forms
from .models import Career, Query


class CareerForm(forms.ModelForm):
    """Form for career applications"""
    
    class Meta:
        model = Career
        fields = ['name', 'email', 'phone', 'interest', 'resume', 'about', 
                  'accuracy_consent', 'data_consent']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full p-3 bg-white border-0 focus:ring-2 focus:ring-[#004B22]',
                'placeholder': 'Your Name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full p-3 bg-white border-0 focus:ring-2 focus:ring-[#004B22]',
                'placeholder': 'your.email@example.com',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full p-3 bg-white border-0 focus:ring-2 focus:ring-[#004B22]',
                'placeholder': '+880 1234567890',
            }),
            'interest': forms.TextInput(attrs={
                'class': 'w-full p-3 bg-white border-0 focus:ring-2 focus:ring-[#004B22]',
                'placeholder': 'e.g., Sales, Marketing, Operations',
            }),
            'resume': forms.FileInput(attrs={
                'class': 'absolute inset-0 opacity-0 cursor-pointer',
                'accept': '.pdf,.doc,.docx',
            }),
            'about': forms.Textarea(attrs={
                'class': 'w-full p-3 bg-white border-0 focus:ring-2 focus:ring-[#004B22]',
                'rows': 5,
                'placeholder': 'Tell us about your experience and qualifications...',
            }),
            'accuracy_consent': forms.CheckboxInput(attrs={
                'class': 'h-5 w-5 mr-3 text-[#004B22] rounded border-[#4E4E4E]',
            }),
            'data_consent': forms.CheckboxInput(attrs={
                'class': 'h-5 w-5 mr-3 text-[#004B22] rounded border-[#4E4E4E]',
            }),
        }
        labels = {
            'name': 'Name',
            'email': 'Email Address',
            'phone': 'Phone',
            'interest': 'Area(s) of Interest',
            'resume': 'Upload Your Resume',
            'about': 'Tell us About Yourself',
            'accuracy_consent': 'I agree that the information I have provided is accurate and true to the best of my knowledge.',
            'data_consent': 'I consent to the collection of my personal data for recruitment purposes.',
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        if resume:
            # Check file size (limit to 5MB)
            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError('Resume file size must be under 5MB.')
            
            # Check file extension
            allowed_extensions = ['.pdf', '.doc', '.docx']
            import os
            ext = os.path.splitext(resume.name)[1].lower()
            if ext not in allowed_extensions:
                raise forms.ValidationError('Only PDF, DOC, and DOCX files are allowed.')
        
        return resume

    def clean(self):
        cleaned_data = super().clean()
        accuracy_consent = cleaned_data.get('accuracy_consent')
        data_consent = cleaned_data.get('data_consent')

        if not accuracy_consent:
            raise forms.ValidationError('You must confirm the accuracy of your information.')
        
        if not data_consent:
            raise forms.ValidationError('You must consent to data collection for recruitment purposes.')

        return cleaned_data


class QueryForm(forms.ModelForm):
    """Form for customer queries"""
    
    class Meta:
        model = Query
        fields = ['full_name', 'phone', 'country_code', 'email', 'subject', 
                  'comments', 'privacy_consent']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'w-full mt-2 p-3 bg-[#00000010] border border-black',
                'placeholder': 'John Doe',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full mt-2 p-3 bg-[#00000010] border border-black border-l-0',
                'placeholder': '+88 01642835664',
            }),
            'country_code': forms.Select(attrs={
                'class': 'bg-[#00000010] border border-black mt-2 p-3 border-r-0',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full mt-2 p-3 bg-[#00000010] border border-black',
                'placeholder': 'example@domain.com',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'w-full mt-2 p-3 bg-[#00000010] border border-black',
                'placeholder': 'Subject of your query',
            }),
            'comments': forms.Textarea(attrs={
                'class': 'w-full mt-2 p-3 bg-[#00000010] border border-black',
                'rows': 4,
                'placeholder': 'Write your comments here...',
            }),
            'privacy_consent': forms.CheckboxInput(attrs={
                'class': 'mr-2',
            }),
        }
        labels = {
            'full_name': 'Full Name',
            'phone': 'Phone Number',
            'country_code': '',
            'email': 'Email',
            'subject': 'Subject',
            'comments': 'Comments',
            'privacy_consent': 'You agree to our friendly privacy policy.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set default country code choices
        self.fields['country_code'].widget.choices = [
            ('BD', 'BD (+88)'),
            ('US', 'US (+1)'),
            ('UK', 'UK (+44)'),
            ('IN', 'IN (+91)'),
            ('CN', 'CN (+86)'),
            ('JP', 'JP (+81)'),
        ]

    def clean(self):
        cleaned_data = super().clean()
        privacy_consent = cleaned_data.get('privacy_consent')

        if not privacy_consent:
            raise forms.ValidationError('You must agree to the privacy policy.')

        return cleaned_data