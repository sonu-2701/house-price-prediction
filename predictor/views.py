import pickle
import os
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Prediction

# Load models
BASE_DIR = os.path.dirname(__file__)

lr_model = pickle.load(open(os.path.join(BASE_DIR, 'ml_model/lr_model.pkl'), 'rb'))
rf_model = pickle.load(open(os.path.join(BASE_DIR, 'ml_model/rf_model.pkl'), 'rb'))



def home(request):
    return render(request, 'index.html')


@login_required
def dashboard(request):
    predictions = Prediction.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'dashboard.html', {'predictions': predictions})



@login_required
def predict(request):
    if request.method == 'POST':
        try:
            # Get form data
            area = float(request.POST.get('area'))
            bedrooms = int(request.POST.get('bedrooms'))
            bathrooms = int(request.POST.get('bathrooms'))
            floors = int(request.POST.get('floors'))
            parking = int(request.POST.get('parking'))  # 0 or 1
            age = int(request.POST.get('age'))
            location = int(request.POST.get('location'))  # 0,1,2
            model_choice = request.POST.get('model')

            # Prepare features
            features = [[area, bedrooms, bathrooms, floors, parking, age, location]]

            # Select model
            if model_choice == 'lr':
                predicted_price = lr_model.predict(features)[0]
                model_used = 'lr'
                model_name = "Linear Regression"
            else:
                predicted_price = rf_model.predict(features)[0]
                model_used = 'rf'
                model_name = "Random Forest"

            # Save to database
            Prediction.objects.create(
                user=request.user,
                area=area,
                bedrooms=bedrooms,
                bathrooms=bathrooms,
                floors=floors,
                parking=bool(parking),
                age=age,
                location=location,
                predicted_price=predicted_price,
                model_used=model_used
            )

            return render(request, 'result.html', {
                'price': round(predicted_price, 2),
                'model': model_name
            })

        except Exception as e:
            return render(request, 'predict.html', {
                'error': f"Error: {str(e)}"
            })

    return render(request, 'predict.html')


@login_required
def delete_prediction(request, id):
    pred = Prediction.objects.get(id=id, user=request.user)
    pred.delete()
    return redirect('dashboard')