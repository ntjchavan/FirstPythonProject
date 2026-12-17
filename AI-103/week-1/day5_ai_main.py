from day5_ai_helper import run_ai_pipeline


def main():
    response = run_ai_pipeline(
        model_name="gpt-4o",
        prompt="Explain Python modules simply.",
        temperature=0.5,
    )
    print(response)


if __name__ == "__main__":
    main()