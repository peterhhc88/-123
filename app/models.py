from django.db import models
from django.contrib.auth.hashers import make_password, identify_hasher
from django.contrib.auth.hashers import check_password as django_check_password

#景点类
class TravelInfo(models.Model):
    id = models.AutoField('id',primary_key=True)
    title = models.CharField('景区名',max_length=255,default='')
    level = models.CharField('等级',max_length=255,default='')
    discount = models.CharField('折扣',max_length=255,default='')
    saleCount = models.CharField('销量',max_length=255,default='')
    province = models.CharField('省份',max_length=255,default='')
    star = models.CharField('热度',max_length=255,default='')
    detailAddress = models.CharField('景点详情地址',max_length=255,default='')
    shortIntro = models.CharField('短评',max_length=255,default='')
    detailUrl = models.CharField('详情地址',max_length=255,default='')
    score = models.CharField('评分',max_length=255,default='')
    price = models.CharField('价格',max_length=255,default='')
    commentsLen = models.CharField('评论个数',max_length=255,default='')
    detailIntro = models.CharField('详情介绍',max_length=2555,default='')
    img_list = models.CharField('图片列表',max_length=2550,default='')
    comments = models.TextField('用户评论',default='')
    cover = models.CharField('封面',max_length=2555,default='')
    createTime = models.DateField('爬取时间',auto_now_add=True)


class User(models.Model):
    id = models.AutoField('id',primary_key=True)
    username = models.CharField('用户名',max_length=255,default='')
    password = models.CharField('密码',max_length=255,default='')
    sex = models.CharField('性别',max_length=255,default='')
    address = models.CharField('地址',max_length=255,default='')
    avatar = models.FileField('头像',upload_to='avatar',default='avatar/default.png')
    textarea = models.CharField('个人简介',max_length=255,default='这个人很懒，什么有没留下。')
    createTime = models.DateField('创建时间',auto_now_add=True)

    def set_password(self, raw_password):
        """使用 Django 的 make_password 加密"""
        self.password = make_password(raw_password)

    def is_password_hashed(self):
        """库中是否为 Django 哈希（注册/已升级用户）；SQL 导入的明文为 False"""
        if not self.password:
            return False
        try:
            identify_hasher(self.password)
            return True
        except ValueError:
            return False

    def check_password(self, raw_password):
        """校验：新用户走哈希；历史 SQL 明文按字符串比对"""
        if not self.password:
            return False
        if self.is_password_hashed():
            return django_check_password(raw_password, self.password)
        return raw_password == self.password

