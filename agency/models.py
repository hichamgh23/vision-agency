from django.db import models

class Solution(models.Model):
    SECTOR_CHOICES = [
        ('FOOD', 'Restauration & Food'),
        ('HEALTH', 'Santé & Bien-être'),
        ('SERVICE', 'Services & Artisans'),
        ('TECH', 'Startups & SaaS'),
        ('WEB', 'Application Web Sur-Mesure'),
        ('SHOP', 'E-commerce & Boutique'),
        ('MOBILE', 'Application Mobile Native (iOS/Android)'), # Nouveau !
    ]
    
    name = models.CharField(max_length=100, verbose_name="Nom de la solution")
    sector = models.CharField(max_length=10, choices=SECTOR_CHOICES, default='FOOD')
    short_description = models.CharField(max_length=255, verbose_name="Accroche courte")
    description = models.TextField(verbose_name="Description détaillée")
    
    # Pour mettre en avant tes pépites (ex: l'app mobile du Mumtaz)
    is_featured = models.BooleanField(default=False, verbose_name="Mettre en avant sur l'accueil")
    
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Prix de départ (€)")
    
    video_demo = models.URLField(blank=True, null=True, verbose_name="Lien vidéo démo")
    live_demo_url = models.URLField(blank=True, null=True, verbose_name="Lien démo live")
    image = models.ImageField(upload_to='solutions/', blank=True, null=True)
    
    tech_stack = models.CharField(max_length=200, default="Django, React Native", verbose_name="Stack technique")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.get_sector_display()})"
