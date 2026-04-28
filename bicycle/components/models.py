# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class ComponentProducts(models.Model):
    qty_compl_product = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    compl = models.ForeignKey('Components', models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey('Products', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Component_products'


class ComponentSuppliers(models.Model):
    zak_price = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    ang_delivery = models.IntegerField(blank=True, null=True)
    supplier = models.ForeignKey('Suppliers', models.DO_NOTHING, blank=True, null=True)
    compl = models.ForeignKey('Components', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Component_suppliers'


class ComponentType(models.Model):
    type_compl = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    percent_lost = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Component_type'


class Components(models.Model):
    name_compl = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    price_unit = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    qty_werehouse = models.IntegerField(blank=True, null=True)
    min_qty = models.IntegerField(blank=True, null=True)
    qty_pack = models.IntegerField(blank=True, null=True)
    unit = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    type = models.ForeignKey(ComponentType, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Components'


class ProductType(models.Model):
    type_product = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    coeff_product = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Product_type'


class ProductionPlan(models.Model):
    period = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    plane_qty = models.IntegerField(blank=True, null=True)
    product = models.ForeignKey('Products', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Production_plan'


class Products(models.Model):
    article = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    name_product = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    min_price = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    type = models.ForeignKey(ProductType, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Products'


class Roles(models.Model):
    name_role = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    descr = models.CharField(max_length=100, db_collation='Cyrillic_General_CI_AS')

    class Meta:
        managed = False
        db_table = 'Roles'

    def __str__(self):
        return self.name_role


class Suppliers(models.Model):
    name_supplier = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    type_supplier = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    inn = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    rating = models.IntegerField(blank=True, null=True)
    date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Suppliers'


class Users(models.Model):
    login = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    password = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS')
    role = models.ForeignKey(Roles, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Users'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150, db_collation='Cyrillic_General_CI_AS')

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255, db_collation='Cyrillic_General_CI_AS')
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100, db_collation='Cyrillic_General_CI_AS')

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128, db_collation='Cyrillic_General_CI_AS')
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150, db_collation='Cyrillic_General_CI_AS')
    first_name = models.CharField(max_length=150, db_collation='Cyrillic_General_CI_AS')
    last_name = models.CharField(max_length=150, db_collation='Cyrillic_General_CI_AS')
    email = models.CharField(max_length=254, db_collation='Cyrillic_General_CI_AS')
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(db_collation='Cyrillic_General_CI_AS', blank=True, null=True)
    object_repr = models.CharField(max_length=200, db_collation='Cyrillic_General_CI_AS')
    action_flag = models.SmallIntegerField()
    change_message = models.TextField(db_collation='Cyrillic_General_CI_AS')
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100, db_collation='Cyrillic_General_CI_AS')
    model = models.CharField(max_length=100, db_collation='Cyrillic_General_CI_AS')

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255, db_collation='Cyrillic_General_CI_AS')
    name = models.CharField(max_length=255, db_collation='Cyrillic_General_CI_AS')
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40, db_collation='Cyrillic_General_CI_AS')
    session_data = models.TextField(db_collation='Cyrillic_General_CI_AS')
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Sysdiagrams(models.Model):
    name = models.CharField(max_length=128, db_collation='Cyrillic_General_CI_AS')
    principal_id = models.IntegerField()
    diagram_id = models.AutoField(primary_key=True)
    version = models.IntegerField(blank=True, null=True)
    definition = models.BinaryField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sysdiagrams'
        unique_together = (('principal_id', 'name'),)
