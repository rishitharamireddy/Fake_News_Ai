"""
Test script to verify the fake news detection model accuracy
"""
import joblib
import pandas as pd

def load_models():
    """Load the trained models"""
    try:
        vectorizer = joblib.load('vectorizer.jb')
        model = joblib.load('lr_model.jb')
        print("✅ Models loaded successfully!")
        return vectorizer, model
    except Exception as e:
        print(f"❌ Error loading models: {e}")
        return None, None

def predict_news(text, vectorizer, model):
    """Predict if news is real or fake"""
    try:
        # Transform the text using the vectorizer
        text_vectorized = vectorizer.transform([text])
        
        # Make prediction
        prediction = model.predict(text_vectorized)[0]
        probability = model.predict_proba(text_vectorized)[0]
        
        # Get confidence scores
        fake_prob = probability[0] * 100  # Probability of being fake
        real_prob = probability[1] * 100  # Probability of being real
        
        result = "REAL" if prediction == 1 else "FAKE"
        confidence = max(fake_prob, real_prob)
        
        return result, confidence, fake_prob, real_prob
    except Exception as e:
        print(f"❌ Error making prediction: {e}")
        return None, None, None, None

def test_model():
    """Test the model with various news examples"""
    
    # Load models
    vectorizer, model = load_models()
    if not vectorizer or not model:
        return
    
    # Test cases - mix of real and fake news examples
    test_cases = [
        {
            "text": "Scientists at NASA have discovered water on Mars using advanced satellite imagery and spectroscopic analysis.",
            "expected": "REAL",
            "description": "Scientific discovery (likely real)"
        },
        {
            "text": "Breaking: Aliens have landed in New York City and are demanding to speak with world leaders immediately.",
            "expected": "FAKE", 
            "description": "Sensational alien claim (likely fake)"
        },
        {
            "text": "The stock market closed higher today after positive economic data was released by the Federal Reserve.",
            "expected": "REAL",
            "description": "Financial news (likely real)"
        },
        {
            "text": "Scientists prove that eating chocolate daily can make you live forever and grants supernatural powers.",
            "expected": "FAKE",
            "description": "Unrealistic health claim (likely fake)"
        },
        {
            "text": "The President announced new infrastructure funding for roads and bridges in a press conference today.",
            "expected": "REAL",
            "description": "Government announcement (likely real)"
        },
        {
            "text": "Local man discovers that WiFi signals are actually mind control devices used by lizard people.",
            "expected": "FAKE",
            "description": "Conspiracy theory (likely fake)"
        }
    ]
    
    print("\n🔍 TESTING FAKE NEWS DETECTION MODEL")
    print("="*60)
    
    correct_predictions = 0
    total_tests = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📰 Test {i}: {test_case['description']}")
        print(f"Expected: {test_case['expected']}")
        print(f"Text: {test_case['text'][:100]}...")
        
        result, confidence, fake_prob, real_prob = predict_news(
            test_case['text'], vectorizer, model
        )
        
        if result:
            print(f"Prediction: {result} (Confidence: {confidence:.1f}%)")
            print(f"Breakdown - Fake: {fake_prob:.1f}%, Real: {real_prob:.1f}%")
            
            # Check if prediction matches expected
            if result == test_case['expected']:
                print("✅ CORRECT")
                correct_predictions += 1
            else:
                print("❌ INCORRECT")
        else:
            print("❌ PREDICTION FAILED")
        
        print("-" * 50)
    
    # Calculate accuracy
    accuracy = (correct_predictions / total_tests) * 100
    print(f"\n📊 RESULTS SUMMARY:")
    print(f"Total Tests: {total_tests}")
    print(f"Correct Predictions: {correct_predictions}")
    print(f"Accuracy: {accuracy:.1f}%")
    
    if accuracy >= 70:
        print("✅ Model performance is GOOD")
    elif accuracy >= 50:
        print("⚠️ Model performance is AVERAGE") 
    else:
        print("❌ Model performance is POOR")
    
    print(f"\n💡 HOW TO USE THE WEB APP:")
    print(f"1. Open http://localhost:8501 in your browser")
    print(f"2. Enter news text in the input box")
    print(f"3. Click 'Predict' to get results")
    print(f"4. Try the test examples above to verify accuracy!")

if __name__ == "__main__":
    test_model()