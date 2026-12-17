
import json

# Simulated AI API response
api_response = '''
{
    "question": "What is Azure AI?",
    "answer": "Azure AI provides services to build intelligent applications.",
    "confidence": 0.95,
    "success": true
}
'''

def process_ai_response(json_text):

    try:
        # Convert JSON into Python dictionary
        response = json.loads(json_text)

        # Extract values
        answer = response["answer"]
        confidence = float(response["confidence"])

        # Evaluate confidence
        if confidence >= 0.90:
            status = "High confidence"
        else:
            status = "Review required"

        # Prepare final result
        result = {
            "answer": answer,
            "confidence": confidence,
            "status": status
        }

        # Save result to file
        with open("processed_result.json", "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4)

        return result

    except (ValueError, TypeError, KeyError, json.JSONDecodeError) as error:
        print("Error processing AI response:", error)
        return None


final_result = process_ai_response(api_response)

print(final_result)

# Output:
# {'answer': 'Azure AI provides services to build intelligent applications.', 'confidence': 0.95, 'status': 'High confidence'}
