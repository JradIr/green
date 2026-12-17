

DEFAULT_PREVENTION_REASON = "No prevention provided"


def prompt_prevention_reason(prompt: str = "Enter your reason: ") -> str:
    """Prompt the user for a reason and return a normalized non-empty string."""
    raw_input = input(prompt)
    cleaned_reason = raw_input.strip()

    if not cleaned_reason:
        return DEFAULT_PREVENTION_REASON

    return cleaned_reason


def main() -> None:
    prevention_reason = prompt_prevention_reason()
    print(prevention_reason)


if __name__ == "__main__":
    main()
