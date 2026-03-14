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
    )
    GENDER_CHOICES=[ 
     ("M","Male"),
     ("F","Female"),
    ]
    role = models.CharField(max_length=3, choices=ROLE_CHOICES,default='ADM',verbose_name="Role")
    date_naissance=models.DateField(null=True,blank=True,verbose_name="Date de naissance")
    telephone=models.CharField(max_length=20,null=True,blank=True,verbose_name="Telephone")
    genre=models.CharField(max_length=1,choices=GENDER_CHOICES,null=True,blank=True,verbose_name="Genre")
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
        user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='admin_profile',verbose_name="Utilisateur")
        is_superuser=True
        role='ADM'
        class Meta:
          verbose_name="Administrateur"
          verbose_name_plural="Administrateurs"
        def __str__(self):
            return self.user.username

#medecin Profile
class Medecin(models.Model):
    spec=[
        ("Généraliste", "Généraliste"),
        ("Allergologie_Immunologie", "Allergologie et Immunologie"),
        ("Allergologie_et_immunologie_pédiatrique", "Allergologie et immunologie pédiatrique"),
        ("Anatomie_humaine", "Anatomie humaine"),
        ("Anatomie_pathologique", "Anatomie pathologique"),
        ("Biochimie_médicale", "Biochimie médicale"),
        ("Biologie_médicale", "Biologie médicale"),
        ("Cardiologie", "Cardiologie"),
        ("Chirurgie_cardio-thoracique", "Chirurgie cardio-thoracique"),
        ("Chirurgie_colorectale", "Chirurgie colorectale"),
        ("Chirurgie_générale", "Chirurgie générale"),
        ("Chirurgie_orthopédique", "Chirurgie orthopédique"),
        ("Chirurgie_plastique_et_reconstructrice", "Chirurgie plastique et reconstructrice"),
        ("Chirurgie_vasculaire", "Chirurgie vasculaire"),
        ("Endocrinologie", "Endocrinologie"),
        ("Endocrinologie_de_la_reproduction_et_Infertilité", "Endocrinologie de la reproduction et Infertilité"),
        ("Gastro-entérologie", "Gastro-entérologie"),
        ("Gériatrie", "Gériatrie"),
        ("Gynécologie", "Gynécologie"),
        ("Hématologie", "Hématologie"),
        ("Histologie", "Histologie"),
        ("Maladies_infectieuses", "Maladies infectieuses"),
        ("Médecine_urgence", "Médecine d'urgence"),
        ("Médecine_familiale", "Médecine familiale"),
        ("Médecine_interne_générale", "Médecine interne générale"),
        ("Médecine_légale", "Médecine légale"),
        ("Médecine_materno-fœtale", "Médecine materno-fœtale"),
        ("Médecine_nucléaire", "Médecine nucléaire"),
        ("Microbiologie_médicale_et_Immunologie", "Microbiologie médicale et Immunologie"),
        ("Néonatologie", "Néonatologie"),
        ("Néphrologie", "Néphrologie"),
        ("Neurochirurgie", "Neurochirurgie"),
        ("Neurologie", "Neurologie"),
        ("Obstétrique", "Obstétrique"),
        ("Oncologie", "Oncologie"),
        ("Oncologie_gynécologique", "Oncologie gynécologique"),
        ("Pharmacologie", "Pharmacologie"),
        ("Physiologie", "Physiologie"),
        ("Pneumologie", "Pneumologie"),
        ("Psychiatrie", "Psychiatrie"),
        ("Radiologie_diagnostique", "Radiologie diagnostique"),
        ("Réanimation_(Soins intensifs)", "Réanimation (Soins intensifs)"),
        ("Rhumatologie", "Rhumatologie"),
        ("Soins_intensifs_pédiatriques", "Soins intensifs pédiatriques"),
        ("Urologie", "Urologie"),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='medecin_profile',verbose_name="Utilisateur")
    specialite= models.CharField(max_length=100,choices=spec,verbose_name="Specialite")
    service=models.ForeignKey(Service,on_delete=models.CASCADE,null=True,blank=True,verbose_name="Service")
    profile_picture = models.ImageField(upload_to='profiles/Medecin', blank=True, null=True,verbose_name="Profile picture")
    class Meta:
      verbose_name="Medecin"
      verbose_name_plural="Medecins"
    
    role='MED'
    def __str__(self):
        return self.user.username
class Laborantin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='Laborantin_profile',verbose_name="Utilisateur")
    profile_picture = models.ImageField(upload_to='profiles/laborantin', blank=True, null=True,verbose_name="Profile picture")
    role='LAB'
    class Meta:
      verbose_name="Laborantin"
      verbose_name_plural="Laborantins"
    def __str__(self):
        return self.user.username


class Infirmiere(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='Infirmiere_Profile',verbose_name="Utilisateur")
    profile_picture = models.ImageField(upload_to='profiles/infirmiere', blank=True, null=True,verbose_name="Profile picture")
    role='INF'
    class Meta:
      verbose_name="Infirmiere"
      verbose_name_plural="Infirmieres"
    def __str__(self):
        return self.user.username


class Patient(models.Model):
  user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='patient_profile',verbose_name="Utilisateur")
  profile_picture = models.ImageField(upload_to='profiles/patient', blank=True, null=True,verbose_name="Profile picture")
  address=models.TextField(verbose_name="L'address")

  role="PAT"
  class Meta:
    verbose_name="Patient"
    verbose_name_plural="Patients"
  def __str__(self):
     return self.user.username
  
class Receptionniste(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='Receptionniste_Profile',verbose_name="Utilisateur")
    profile_picture = models.ImageField(upload_to='profiles/Receptionniste', blank=True, null=True,verbose_name="Profile picture")
    class Meta:
      verbose_name="Receptionniste"
      verbose_name_plural="Receptionnistes"
    
    role='REC'
    def __str__(self):
        return self.user.username


   