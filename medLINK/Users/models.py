from django.conf import settings
from django.contrib.auth.models import Group
from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADM', 'Administrator'),
        ('LAB', 'Laborantin'),
        ('MED', 'Medecin'),
        ('INF', 'Infirmiere'),
        ('PAT', 'Patient'),
        ('REC', 'Receptionniste'),
        ('PHA','Pharmacie'),
        ('CS','Chef servise'),
    )
    GENDER_CHOICES=[ 
     ("M","Male"),
     ("F","Female"),
    ]
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True,verbose_name="Profile picture")
    role = models.CharField(max_length=3, choices=ROLE_CHOICES,default='ADM',verbose_name="Role")
    date_naissance=models.DateField(null=True,blank=True,verbose_name="Date de naissance")
    telephone=models.CharField(max_length=20,null=True,blank=True,verbose_name="Telephone")
    genre=models.CharField(max_length=1,choices=GENDER_CHOICES,null=True,blank=True,verbose_name="Genre")
    last_seen = models.DateTimeField(null=True, blank=True)
    @property
    def is_online(self):
        
        if self.last_seen:
            from django.utils import timezone
            from datetime import timedelta
            return timezone.now() - self.last_seen < timedelta(minutes=5)
        return False
    def __str__(self):
        return self.username

class Service(models.Model):
    nom=models.CharField(max_length=100,verbose_name="Nom du service")
    class Meta:
        verbose_name="service"
        verbose_name_plural="services"
    def __str__(self):
         return self.nom
class Administrateur(models.Model):
        user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='admin_profile',verbose_name="Utilisateur", unique=True)
        is_superuser=True
        
        role='ADM'
        class Meta:
          verbose_name="Administrateur"
          verbose_name_plural="Administrateurs"
        def __str__(self):
            return self.user.username

#medecin Profile
class Specialite(models.Model):
    nom = models.CharField(max_length=50 )
    
    class Meta:
      verbose_name = "Specialite"
      verbose_name_plural = "Specialite"
    def __str__(self):
      return self.nom
class Medecin(models.Model):
    is_superuser=False
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='medecin_profile',verbose_name="Utilisateur", unique=True)
    specialite= models.ForeignKey(Specialite, on_delete=models.CASCADE,verbose_name="Specialite")
    service=models.ForeignKey(Service,on_delete=models.CASCADE,null=True,blank=True,verbose_name="Service")
    
    class Meta:
      verbose_name="Medecin"
      verbose_name_plural="Medecins"
    
    role='MED'
    def __str__(self):
        return self.user.username
class Laborantin(models.Model):
    is_superuser=False
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='Laborantin_profile',verbose_name="Utilisateur", unique=True)
    
    role='LAB'
    class Meta:
      verbose_name="Laborantin"
      verbose_name_plural="Laborantins"
    def __str__(self):
        return self.user.username


class Pharmacie(models.Model):
    is_superuser=False
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='Pharmacie_profile',verbose_name="Utilisateur", unique=True)
    
    role='PHA'
    class Meta:
      verbose_name="Pharmacie"
      verbose_name_plural="Pharmaciens"
    def __str__(self):
        return self.user.username
    
class ChefServise(models.Model):
    is_superuser=False
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='ChefServise_profile',verbose_name="Utilisateur", unique=True)
    
    role='CS'
    class Meta:
      verbose_name="Chef servise"
      verbose_name_plural="Chefs servise"
    def __str__(self):
        return self.user.username

class Infirmiere(models.Model):
    is_superuser=False
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='Infirmiere_Profile',verbose_name="Utilisateur", unique=True)
    
    role='INF'
    class Meta:
      verbose_name="Infirmiere"
      verbose_name_plural="Infirmieres"
    def __str__(self):
        return self.user.username


class Patient(models.Model):
  is_superuser=False
  user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='patient_profile',verbose_name="Utilisateur", unique=True)
  
  address=models.TextField(verbose_name="L'address")
  
  role="PAT"
  class Meta:
    verbose_name="Patient"
    verbose_name_plural="Patients"
  def __str__(self):
     return self.user.username
  
class Receptionniste(models.Model):
    is_superuser=False
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='Receptionniste_Profile',verbose_name="Utilisateur", unique=True)
    
    class Meta:
      verbose_name="Receptionniste"
      verbose_name_plural="Receptionnistes"
    
    role='REC'
    def __str__(self):
        return self.user.username


   