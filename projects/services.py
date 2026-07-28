from django.utils import timezone

def complete_task(task):
    task.completed_at = timezone.now().date()
    task.save()
    update_project_progress(task.project_phase_id.project_id)

def update_project_progress(project):
    total_tasks = 0
    completed_tasks = 0

    for phase in project.projectphase_set.all():
        tasks = phase.task_set.all()

        total_tasks += tasks.count()
        completed_tasks += tasks.filter(
            completed_at__isnull=False
        ).count()

    if total_tasks == 0:
        project.progress = 0
    else:
        project.progress = int(
            (completed_tasks / total_tasks) * 100
        )

    project.save()


