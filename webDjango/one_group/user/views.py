from django.shortcuts import render, redirect,HttpResponse
from . import  models
import datetime
from django.conf import settings
import os
import base64
from  PIL import Image
# Create your views here.
def login(request):
    # data = models.Leader.objects.all()
    if request.method=='GET':
        #提取cookies
        name = request.COOKIES.get('name','')
        password = request.COOKIES.get('password','')
        if name not in '' and password not in '':
            return render(request,'gongneng.html')

        return  render(request,'login.html',{'name':name,"password":password})
    else:
        #检验密码和用户名是否正确
        name = request.POST.get('name')
        password = request.POST.get("password")
        b = models.User.objects.all()
        #获取返回对象

        r =  render(request,'gongneng.html')
        for i in b:
            if i.name in name and i.pawd in password:
                #判是否勾选3天免登录
                if request.POST.get('c')=='on':
                      r.set_cookie("name",name,max_age=60*60*24*3) #保持3天
                      r.set_cookie('password',password,max_age=60*60*24*3) #保持3天
                return r

        return  render(request,'login.html',{'err':'密码或账号不对'})


def show(request):
    id = request.GET.get('id')
    # 查找书籍中对于的id编号
    data = models.Clerk.objects.filter(leader__exact=int(id))
    datamax = models.Leader.objects.get(Id__exact=int(id))
    return  render(request,'show.html',{'data':data,'datamax':datamax})

def Img(request):
    # 获取上传文件的全部信息
    img_txet =  request.FILES.get('photo')
    name =  request.FILES.get('photo').name
   #保存的上传图片
    with open(r"D:\pythonProject2\webDjango\one_group\user\static\img"+r"\\"+name, 'ab') as fp:
        # 如果上传的图片非常大，就通过chunks()方法分割成多个片段来上传
        for chunk in img_txet.chunks():
            fp.write(chunk)
    img_tiem=datetime.datetime.now()
    #图片信息保存在数据库中
    b=models.Salimg(name=str(name),time=str(img_tiem))
    b.save()



    return render(request, 'xianshi.html', { 'name':name,'time':img_tiem})


def fenxiang(request):
   # 获取上传文件的图片信息

    b= models.Salimg
    img_list = b.objects.all()


    return  render(request,'img.html',{'img_list':img_list})


def  liaotian(request):
             if   request.method=='POST':
                     data= request.POST.get('da')
                     img_tiem = datetime.datetime.now()
                     a = models.Text(txt=str(data),time=str(img_tiem))
                     a.save()
             data_list=models.Text.objects.all()
             print('数据已经保存下来了')
             return render(request, 'liaotian.html', {'data_list': data_list})

def gongneng(request):
             id = request.GET.get("id")
             if id =="1":
                 return  render(request,'xianshi.html')
             elif id =="2":
                 return  render(request,'liaotian.html')
             elif id =="3":
                 return  render(request,"GongNengQu.html")

def  GongNengQu(request):
      return  render(request,"GongNengQu.html")
