from django.db import models

# Create your models here.

from django.db import models

# Create your models here.

#领导表
class Leader(models.Model):
    Id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=20)
    Job  = models.CharField(max_length=20)
    class Meta():
        db_table = 'Leader'
#队员表
class  Clerk(models.Model):
    Id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=20)
    Bir = models.DateField()
    #设置外键
    leader = models.ForeignKey('Leader',on_delete=models.CASCADE)
    class Meta():
        db_table='clerk'


#账户和密码
class User(models.Model):
    Id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)
    pawd = models.CharField(max_length=50)
    class Meta():
        db_table='user'


#
#保存图片
class Salimg(models.Model):
    Id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=150)
    time = models.CharField(max_length=150)
    class Meta():
        db_table='salimg'


#保存聊天记录
class  Text(models.Model):
    Id = models.AutoField(primary_key=True)
    time = models.CharField(max_length=150)
    txt=models.CharField(max_length=500)
    class Meta():
        db_table='text'
