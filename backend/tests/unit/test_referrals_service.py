import pytest

from app.models import ReferralStatus, UserRole
from app.services.referrals import can_edit_referral, can_transition

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("current", "target", "expected"),
    [
        (ReferralStatus.draft, ReferralStatus.submitted, True),
        (ReferralStatus.draft, ReferralStatus.approved, False),
        (ReferralStatus.submitted, ReferralStatus.in_review, True),
        (ReferralStatus.in_review, ReferralStatus.approved, True),
        (ReferralStatus.approved, ReferralStatus.cancelled, False),
        (ReferralStatus.returned, ReferralStatus.submitted, True),
    ],
)
def test_can_transition(current, target, expected):
    assert can_transition(current, target) is expected


@pytest.mark.parametrize(
    ("status", "role", "expected"),
    [
        (ReferralStatus.draft, UserRole.requester, True),
        (ReferralStatus.submitted, UserRole.requester, False),
        (ReferralStatus.returned, UserRole.requester, True),
        (ReferralStatus.draft, UserRole.admin, True),
        (ReferralStatus.draft, UserRole.regulator, False),
    ],
)
def test_can_edit_referral(status, role, expected):
    assert can_edit_referral(status, role) is expected
