from django.shortcuts import redirect, render
from recipeApp.models import * 


def homePage(request):
    data=recipeModel.objects.all()
    
    context={
        'recipes':data,
    }
    return render(request, 'home.html', context)

def recipePage(request):
    if request.method=='POST':
        names=request.POST.get('name'),
        descriptions=request.POST.get('description'),
        categories=request.POST.get('category'),
        images=request.FILES.get('image'),

        recipeModel.objects.create(
            name=names,
            description=descriptions,
            category=categories,
            image=images,
        )
        return redirect('recipe')

    return render(request, 'recipe.html',)


def ingredientPage(request):
    data=recipeModel.objects.all()
    
    context={
        'recipes':data,
    }

    return render(request, 'ingredient.html', context)
