from django import forms


class OrderPredictionForm(forms.Form):
    delivery_address = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Enter your full delivery address..."}),
        label="Delivery Address",
    )
