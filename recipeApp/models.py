from django.db import models

class recipeModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True)
    category=models.TextField(null=True)
    recipeImage=models.ImageField(max_length=100, blank=True, null=True, upload_to='templates/image')
    
    def __str__(self):
        return self.name
    
class ingredientModel(models.Model):
    recipe=models.ForeignKey(recipeModel, on_delete=models.CASCADE, related_name='recipe_name', null=True)
    name=models.CharField(max_length=100, null=True)
    quantity=models.FloatField(null=True)
    unit_price=models.FloatField(null=True)
    cost=models.FloatField(null=True, blank=True)
    
    def __str_(self):
        return self.recipe.name