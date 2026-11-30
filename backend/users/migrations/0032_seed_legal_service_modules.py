from django.db import migrations

def seed_legal_service_modules(apps, schema_editor):
    CustomDynamicPage = apps.get_model('users', 'CustomDynamicPage')
    Folder = apps.get_model('folders', 'Folder')

    modules = [
        {
            'title': 'Court Cases',
            'slug': 'court-cases',
            'icon': 'Gavel',
            'description': 'Litigation records, court notices, hearings, legal petitions, and case files.',
            'order': 1
        },
        {
            'title': 'Policy',
            'slug': 'policy',
            'icon': 'Policy',
            'description': 'Institutional policies, statutory guidelines, codes of conduct, and compliance manuals.',
            'order': 2
        },
        {
            'title': 'Complaint Issues & Enquiries',
            'slug': 'complaint-issues-enquirys',
            'icon': 'ReportProblem',
            'description': 'Grievance redressal dossiers, enquiry committee proceedings, reports, and dispute records.',
            'order': 3
        },
        {
            'title': 'Loss',
            'slug': 'loss',
            'icon': 'TrendingDown',
            'description': 'Institutional asset loss claims, damages, liability assessments, and insurance records.',
            'order': 4
        }
    ]

    default_crud = {
        'create': True,
        'read': True,
        'update': True,
        'delete': True,
        'upload': True,
        'download': True,
        'share': True,
        'approve': False,
        'export': True
    }

    for m in modules:
        slug = m['slug']
        page = CustomDynamicPage.objects.filter(slug=slug).first()
        if not page:
            page = CustomDynamicPage.objects.create(
                title=m['title'],
                slug=slug,
                icon=m['icon'],
                route=f"/custom-page/{slug}",
                description=m['description'],
                order=m['order'],
                page_type='Folder Repository',
                is_published=True,
                is_enabled=True,
                allowed_roles=['Super Admin', 'Admin', 'User'],
                crud_permissions=default_crud
            )
        else:
            page.title = m['title']
            page.icon = m['icon']
            page.route = f"/custom-page/{slug}"
            page.description = m['description']
            page.is_published = True
            page.is_enabled = True
            page.allowed_roles = ['Super Admin', 'Admin', 'User']
            page.save()

        root_folder = None
        if getattr(page, 'root_folder_id', None):
            try:
                root_folder = Folder.objects.filter(id=int(page.root_folder_id)).first()
            except Exception:
                pass
        if not root_folder:
            root_folder = Folder.objects.filter(name=page.title, module_type='custom_page', custom_page=page, parent=None).first()
        if not root_folder:
            root_folder = Folder.objects.create(
                name=page.title,
                module_type='custom_page',
                custom_page=page,
                parent=None,
                is_deleted=False
            )
        page.root_folder_id = str(root_folder.id)
        page.root_folder_name = root_folder.name
        page.save()

def reverse_noop(apps, schema_editor):
    pass

class Migration(migrations.Migration):

    dependencies = [
        ('users', '0031_emailnotificationsetting_always_require_login_redirect_and_more'),
        ('folders', '0015_alter_folder_status'),
    ]

    operations = [
        migrations.RunPython(seed_legal_service_modules, reverse_noop),
    ]
