"""A beginner-friendly expense and split-bill tracker using collections."""

from collections import Counter, defaultdict, deque


expenses = []
people = set()
recent_expenses = deque(maxlen=5)


def read_amount():
	"""Read a positive amount and return it as whole cents."""
	while True:
		try:
			amount = float(input("Amount: $"))
			if amount <= 0:
				print("Enter an amount greater than zero.")
				continue
			return round(amount * 100)
		except ValueError:
			print("Please enter a valid number, such as 12.50.")


def add_expense():
	description = input("What was the expense for? ").strip() or "Expense"
	payer = input("Who paid? ").strip()
	if not payer:
		print("Payer cannot be blank.")
		return

	amount_cents = read_amount()
	category = input("Category (for example, food or travel): ").strip().title()
	if not category:
		category = "Other"

	names = input("Split between (comma-separated names; blank = payer): ").strip()
	participants = {name.strip() for name in names.split(",") if name.strip()}
	if not participants:
		participants = {payer}

	people.add(payer)
	people.update(participants)
	expense = {
		"description": description,
		"payer": payer,
		"amount_cents": amount_cents,
		"category": category,
		"participants": participants,
	}
	expenses.append(expense)
	recent_expenses.append(expense)
	print("Expense added.")


def show_summary():
	if not expenses:
		print("\nNo expenses recorded yet.\n")
		return

	paid_by_person = defaultdict(int)
	owed_by_person = defaultdict(int)
	category_totals = Counter()
	total_cents = 0

	for expense in expenses:
		amount = expense["amount_cents"]
		total_cents += amount
		paid_by_person[expense["payer"]] += amount
		category_totals[expense["category"]] += amount

		# Distribute leftover cents consistently for an exact split.
		participants = sorted(expense["participants"])
		share, extra_cents = divmod(amount, len(participants))
		for index, person in enumerate(participants):
			owed_by_person[person] += share + (index < extra_cents)

	print("\n--- Expense Summary ---")
	print(f"Total spent: ${total_cents / 100:.2f}")
	print("\nBalances (positive = should receive, negative = owes):")
	for person in sorted(people):
		balance = paid_by_person[person] - owed_by_person[person]
		print(f"  {person}: ${balance / 100:+.2f}")

	print("\nSpending by category:")
	for category, amount in category_totals.most_common():
		print(f"  {category}: ${amount / 100:.2f}")

	print("\nRecent expenses:")
	for expense in recent_expenses:
		print(
			f"  {expense['description']} - ${expense['amount_cents'] / 100:.2f}"
			f" (paid by {expense['payer']})"
		)
	print()


def main():
	print("Smart Expense & Split-Bill Tracker")
	while True:
		print("1. Add an expense")
		print("2. View summary and balances")
		print("3. Quit")
		choice = input("Choose an option: ").strip()

		if choice == "1":
			add_expense()
		elif choice == "2":
			show_summary()
		elif choice == "3":
			print("Goodbye!")
			break
		else:
			print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
	main()
