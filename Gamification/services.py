from django.db import transaction
from users.models import User
from .models import PointRule, PointHistory, Badge, UserBadge


@transaction.atomic
def award_points(user, action):
    """
    Awards points to a user based on a PointRule.
    Records the transaction and awards badges if thresholds are reached.
    """

    rule = PointRule.objects.filter(action=action).first()

    if not rule:
        return 0

    # Update user's points
    user.points += rule.points
    user.save(update_fields=["points"])

    # Save history
    PointHistory.objects.create(
        user=user,
        action=rule.action,
        points=rule.points
    )

    # Award badges if necessary
    check_badges(user)

    return rule.points


def check_badges(user):
    """
    Award badges once when the user's points
    reach the required threshold.
    """

    badges = Badge.objects.all()

    for badge in badges:
        if user.points >= badge.threshold:
            UserBadge.objects.get_or_create(
                user=user,
                badge=badge
            )


def get_leaderboard(limit=10):
    return User.objects.order_by("-points")[:limit]


def get_point_history(user):
    return PointHistory.objects.filter(
        user=user
    ).order_by("-created_at")


def get_user_badges(user):
    return UserBadge.objects.filter(
        user=user
    )


