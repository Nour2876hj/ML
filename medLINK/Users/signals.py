from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User,Medecin,Laborantin,Infirmiere,Receptionniste,Administrateur,Pharmacie,ChefServise
@receiver(post_save, sender=User)
def create_admin_profile_for_admin_user(sender, instance, created, **kwargs):
    if created and instance.role == 'ADM':
        Administrateur.objects.get_or_create(user=instance)

@receiver(post_save, sender=Administrateur)
def set_user_role_for_admin_profile(sender, instance, created, **kwargs):
    if created and instance.user.role != 'ADM':
        instance.user.role = 'ADM'
        instance.user.is_superuser = True
        instance.user.save()
        
@receiver(post_save, sender=User)
def update_admin_profile_on_role_change(sender, instance, **kwargs):
    if instance.role == 'ADM':
        Administrateur.objects.get_or_create(user=instance)
    else:
        Administrateur.objects.filter(user=instance).delete()

@receiver(post_save, sender=User)
def create_Pharmacie_profile_for_admin_user(sender, instance, created, **kwargs):
    if created and instance.role == 'PHA':
        Pharmacie.objects.get_or_create(user=instance)


@receiver(post_save, sender=Pharmacie)
def set_user_role_for_Pharmacie_profile(sender, instance, created, **kwargs):
    if created and instance.user.role != 'PHA':
        instance.user.role = 'PHA'
        instance.user.is_superuser = False
        instance.user.save()
        
@receiver(post_save, sender=User)
def update_Pharmacie_profile_on_role_change(sender, instance, **kwargs):
    if instance.role == 'PHA':
        Pharmacie.objects.get_or_create(user=instance)
    else:
        Pharmacie.objects.filter(user=instance).delete()


@receiver(post_save, sender=User)
def create_ChefServise_profile_for_admin_user(sender, instance, created, **kwargs):
    if created and instance.role == 'CS':
        ChefServise.objects.get_or_create(user=instance)

@receiver(post_save, sender=ChefServise)
def set_user_role_for_ChefServise_profile(sender, instance, created, **kwargs):
    if created and instance.user.role != 'CS':
        instance.user.role = 'CS'
        instance.user.is_superuser = False
        instance.user.save()
        
@receiver(post_save, sender=User)
def update_Pharmacie_profile_on_role_change(sender, instance, **kwargs):
    if instance.role == 'CS':
        ChefServise.objects.get_or_create(user=instance)
    else:
        ChefServise.objects.filter(user=instance).delete()



@receiver(post_save, sender=User)
def create_medecin_profile_for_admin_user(sender, instance, created, **kwargs):
    if created and instance.role == 'MED':
        Medecin.objects.get_or_create(user=instance)


@receiver(post_save, sender=Medecin)
def set_user_role_for_medecin_profile(sender, instance, created, **kwargs):
    if created and instance.user.role != 'MED':
        instance.user.role = 'MED'
        instance.user.is_superuser = False
        instance.user.save()
        
@receiver(post_save, sender=User)
def update_medecin_profile_on_role_change(sender, instance, **kwargs):
    if instance.role == 'MED':
        Medecin.objects.get_or_create(user=instance)
    else:
        Medecin.objects.filter(user=instance).delete()


@receiver(post_save, sender=User)
def create_Infirmiere_Profile_for_admin_user(sender, instance, created, **kwargs):
    if created and instance.role == 'INF':
        Infirmiere.objects.get_or_create(user=instance)


@receiver(post_save, sender=Infirmiere)
def set_user_role_for_Infirmiere_Profile(sender, instance, created, **kwargs):
    if created and instance.user.role != 'INF':
        instance.user.role = 'INF'
        instance.user.is_superuser = False
        instance.user.save()
        
@receiver(post_save, sender=User)
def update_Infirmiere_Profile_on_role_change(sender, instance, **kwargs):
    if instance.role == 'INF':
        Infirmiere.objects.get_or_create(user=instance)
    else:
        Infirmiere.objects.filter(user=instance).delete()


@receiver(post_save, sender=User)
def create_Laborantin_profile_for_admin_user(sender, instance, created, **kwargs):
    if created and instance.role == 'LAB':
        Laborantin.objects.get_or_create(user=instance)


@receiver(post_save, sender=Laborantin)
def set_user_role_for_Laborantin_profile(sender, instance, created, **kwargs):
    if created and instance.user.role != 'LAB':
        instance.user.role = 'LAB'
        instance.user.is_superuser = False
        instance.user.save()
        
@receiver(post_save, sender=User)
def update_Laborantin_profile_on_role_change(sender, instance, **kwargs):
    if instance.role == 'LAB':
        Laborantin.objects.get_or_create(user=instance)
    else:
        Laborantin.objects.filter(user=instance).delete()

@receiver(post_save, sender=User)
def create_Receptionniste_profile_for_admin_user(sender, instance, created, **kwargs):
    if created and instance.role == 'REC':
        Receptionniste.objects.get_or_create(user=instance)

@receiver(post_save, sender=Receptionniste)
def set_user_role_for_Receptionniste_profile(sender, instance, created, **kwargs):
    if created and instance.user.role != 'REC':
        instance.user.role = 'REC'
        instance.user.is_superuser = False
        instance.user.save()
        
@receiver(post_save, sender=User)
def update_Receptionniste_profile_on_role_change(sender, instance, **kwargs):
    if instance.role == 'REC':
        Receptionniste.objects.get_or_create(user=instance)
    else:
        Receptionniste.objects.filter(user=instance).delete()



