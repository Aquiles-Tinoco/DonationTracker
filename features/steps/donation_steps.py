from behave import given, when, then
from donation_tracker import add_donation, view_donations, donations


@given("the donation system is running")
def step_system_running(context):
    donations.clear()


@when("the user enters a donation amount of {amount:g}")
def step_enter_donation(context, amount):
    context.result = add_donation(amount)


@then("the donation should be recorded successfully")
def step_donation_success(context):
    assert context.result == "Donation recorded successfully"


@then("an invalid donation message should be displayed")
def step_invalid_donation(context):
    assert context.result == "Invalid donation amount"


@given("a donation of {amount:g} has been recorded")
def step_donation_recorded(context, amount):
    add_donation(amount)


@when("the user chooses to view donations")
def step_view_donations(context):
    context.result = view_donations()


@then("the donation list should show {amount:g}")
def step_donation_list(context, amount):
    assert amount in context.result