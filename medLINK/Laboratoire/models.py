from django.db import models
from Users.models import Service,Medecin,Patient
class DonneesAnalyse(models.Model):
   Tub=[
      ('TEDTA','Tube EDTA'),
      ('TCitrate','Tube Citrate'),
      ('Tsec','Tube sec'),
      ('THéparine','Tube Héparine'),
      ('Tstérile','Tube stérile'),
      ('EStubes','Écouvillons stériles dans tubes'),
      ('TFluorure','Tube Fluorure'),
      ("Fhémoculture","Flacons d'hémoculture"),
      ('Fstérile','Flacon stérile'),
      ('Pstérile','Pot stérile'),
      ('MTbactérien','milieu de transport bactérien')
   ]
   Type=[
      ('Hema','Hématologie'),
      ('Bio','Biochimie'),
      ('Bac','Bacteriologie'),
      ('Para','Parasitologie'),
      ('Sero','Sérologie'),
      ('Hor','Hormonologie'),
      ('BioM','Biologie moléculaire')
   ]
   U=[
       ('g/L','g/L'),
       ('g/dL','g/dL'),
       ('mg/L','mg/L'),
       ('pg/mL','pg/mL'),
       ('µg/dL','µg/dL'),
       ('ng/mL','ng/mL'),
       ('mg/24h','mg/24h'),
       ('g/24h','g/24h'),
       ('pg','pg'),
       ('µg/24h','µg/24h'),
       ('%','%'),
       ('µmol/L','µmol/L'),
       ('mmol/L','mmol/L'),
       ('mmol/24h','mmol/24h'),
       ('mL/min','mL/min'),
       ('fL','fL'),
       ('µm³','µm³'),
       ('mm','mm'),
       ('mEq','mEq'),
       ('mEq/l','mEq/l'),
       ('mEq/24h','mEq/24h'),
       ('UI/L','UI/L'),
       ('torr(mm Hg)','torr(mm Hg)'),
       ('KPa','KPa'),
       ('cellules/µL','cellules/µL'),
       ('10¹²/L','10¹²/L'),
       ('10⁹/L','10⁹/L'),
       ('mU/L','mU/L'),
   ]
   nom=models.CharField(max_length=100,verbose_name="Nom de l'analyse")
   type_analyse=models.CharField(max_length=40,choices=Type,verbose_name="Type d'analyse")
   tub=models.CharField(max_length=12,choices=Tub,verbose_name='Tube/Flacons/Ecouvillons/Pot')

   valeurs_reference_specifique_genre=models.BooleanField(default=True,help_text="Est-ce que ces valeurs de reference varient selon le genre?",verbose_name='Valeurs reference pour Genre')
   valeurs_reference_inferieur_female=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour female')
   valeurs_reference_superieur_female=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour female')
   valeurs_reference_inferieur_male=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour male')
   valeurs_reference_superieur_male=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour male')

   valeurs_reference_specifique_age=models.BooleanField(default=False,help_text="Est-ce que ces valeurs de reference varient selon l'age?")
   valeurs_reference_inferieur_adulte=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour adulte')
   valeurs_reference_superieur_adulte=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour adulte')
   valeurs_reference_inferieur_enfant=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour enfant')
   valeurs_reference_superieur_enfant=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour enfant')
   valeurs_reference_inferieur_nouveaune=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour nouveau-né')
   valeurs_reference_superieur_nouveaune=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour nouveau-né')

   valeurs_reference_specifique_phase=models.BooleanField(default=False,help_text="Ces resultats dependent-ils du jour du cycle ou vous avez fait le prelevement?")
   valeurs_reference_inferieur_phase1=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour phase foliculaire')
   valeurs_reference_superieur_phase1=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour phase foliculaire')
   valeurs_reference_inferieur_phase2=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour phase ovulatoire')
   valeurs_reference_superieur_phase2=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour phase ovulatoire')
   valeurs_reference_inferieur_phase3=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour phase lutéale')
   valeurs_reference_superieur_phase3=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour phase lutéale')
   valeurs_reference_inferieur_phase4=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour phase post ménopeuse')
   valeurs_reference_superieur_phase4=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour phase post ménopeuse')

   valeurs_reference_specifique_niveaux_classification=models.BooleanField(default=False,help_text="Est-ce que cette analyse a des niveaux de classification(carence,insuffisance,suffisance,toxicité)?")
   valeurs_reference_inferieur_niveaux_classification1=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour carence')
   valeurs_reference_superieur_niveaux_classification1=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour carence')
   valeurs_reference_inferieur_niveaux_classification2=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour insuffisance')
   valeurs_reference_superieur_niveaux_classification2=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour insuffisance')
   valeurs_reference_inferieur_niveaux_classification3=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour suffisance')
   valeurs_reference_superieur_niveaux_classification3=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour suffisance')
   valeurs_reference_inferieur_niveaux_classification4=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur pour toxicité')
   valeurs_reference_superieur_niveaux_classification4=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur pour toxicité')

   valeurs_reference_inferieur=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference inferieur')
   valeurs_reference_superieur=models.FloatField(blank=True, null=True,max_length=200,verbose_name='Valeur reference superieur')

   unite=models.CharField(max_length=20,choices=U,null=True,blank=True,verbose_name="Unite du valeur")
   remarque=models.TextField(blank=True, null=True,max_length=300,verbose_name="Remarque")
     
class ResultatAnalyse(models.Model):
    Type=[
       ('Hema','Hématologie'),
       ('Bio','Biochimie'),
       ('Bac','Bacteriologie'),
       ('Para','Parasitologie'),
       ('Sero','Sérologie'),
       ('Hor','Hormonologie'),
       ('BioM','Biologie moléculaire')
    ]
    GS=[
       ('A+','A+ Rh:Positif'),
       ('A-','A- Rh:Négatif'),
       ('B+','B+ Rh:Positif'),
       ('B-','B- Rh:Négatif'),
       ('AB+','AB+ Rh:Positif'),
       ('AB-','AB- Rh:Négatif'),
       ('O+','O+ Rh:Positif'),
       ('O-','O- Rh:Négatif'),
    ]
    UCD=[
       ("g","g"),
       ("mg","mg"),
       ("ug","ug"),
       ("mcg","mcg")
    ]
    DCN=[
       ("S","Sensible"),
       ("I","Intermediaire"),
       ("R","Resistant")
    ]
    code=models.IntegerField(blank=True, null=True,verbose_name='CODE')
    patient = models.OneToOneField(Patient, on_delete=models.CASCADE,verbose_name="Patient")
    service=models.OneToOneField(Service, on_delete=models.CASCADE,null=True,blank=True,verbose_name='service')
    medecin=models.OneToOneField(Medecin, on_delete=models.CASCADE,verbose_name="Medecin")
    analyses=models.OneToOneField(DonneesAnalyse, on_delete=models.CASCADE,null=True,blank=True,verbose_name='Analyses')
    resulta=models.CharField(max_length=200,null=True,blank=True,verbose_name='Resulta')
    gs=models.CharField(max_length=3,choices=GS,null=True,blank=True,verbose_name="GS(groupe sanguin)")
    numbre_antibiotique_teste=models.CharField(max_length=2,choices=[("1","1"),("2","2"),("3","3"),("4","4"),("5","5"),("6","6"),("7","7"),("8","8"),("9","9"),("10","10")])
    antibiotique_teste=models.CharField(max_length=500,null=True,blank=True,verbose_name="Antibiotique")
    charge_du_disque=models.CharField(max_length=100,null=True,blank=True,verbose_name="Charge du disque")
    unite_charge_du_disque=models.CharField(max_length=30,choices=UCD,null=True,blank=True,verbose_name='Unite charge du disque')
    diametre_critique_note=models.CharField(max_length=10,choices=DCN,null=True,blank=True,verbose_name="Diametre critique")
    nom_parasite=models.CharField(max_length=100,verbose_name="Nom du parasite")
    image=models.BooleanField(default=False,help_text="Voulez-vous ajouter une image?")
    nom_image=models.CharField(max_length=50,blank=True, null=True,verbose_name="Nom d'image")
    image_ajouter= models.ImageField(upload_to='ResultatAnalyse/', blank=True, null=True)
    remarque=models.TextField(max_length=300,verbose_name="Remarque")
    class Meta:
      verbose_name="Resultat d'analyse"
      verbose_name_plural="Resultats d'analyse"
    def __str__(self):
        return self.patient.user.username