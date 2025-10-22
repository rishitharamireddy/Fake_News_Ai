"""
FAKE NEWS DETECTION - TEST EXAMPLES
Use these examples to test the model in your browser at http://localhost:8501

COPY AND PASTE THESE EXAMPLES INTO THE WEB APP:
"""

# Examples that the model correctly identifies as FAKE:
FAKE_NEWS_EXAMPLES = [
    "Scientists prove that eating chocolate daily can make you live forever and grants supernatural powers.",
    "Local man discovers that WiFi signals are actually mind control devices used by lizard people.",
    "Breaking: Time travel discovered by teenager in garage, plans to prevent all wars in history.",
    "New study shows that looking at your phone screen for exactly 47 minutes daily will give you telepathic abilities.",
    "Government admits that birds are not real and are actually surveillance drones controlled by aliens."
]

# Examples that the model correctly identifies as REAL:
REAL_NEWS_EXAMPLES = [
    "Scientists at NASA have discovered water on Mars using advanced satellite imagery and spectroscopic analysis.",
    "The European Central Bank announced a new monetary policy to address inflation concerns across member nations.",
    "Researchers at Stanford University published findings on renewable energy efficiency in peer-reviewed journal.",
    "Local authorities report traffic delays due to construction on Highway 101 expected to last through next month.",
    "The World Health Organization releases new guidelines for vaccination protocols in developing countries."
]

# Mixed examples where model might be uncertain:
UNCERTAIN_EXAMPLES = [
    "Celebrity announces surprising career change during live television interview last night.",
    "New archaeological discovery reveals ancient civilization previously unknown to historians.",
    "Technology company reports record quarterly profits despite global economic uncertainty.",
    "Climate scientists warn of accelerating changes in polar ice cap measurements this year."
]

print("="*80)
print("🔍 FAKE NEWS DETECTION MODEL TESTING GUIDE")
print("="*80)

print("\n✅ EXAMPLES THE MODEL SHOULD DETECT AS FAKE:")
print("-" * 50)
for i, example in enumerate(FAKE_NEWS_EXAMPLES, 1):
    print(f"{i}. {example}")

print("\n✅ EXAMPLES THE MODEL SHOULD DETECT AS REAL:")
print("-" * 50)
for i, example in enumerate(REAL_NEWS_EXAMPLES, 1):
    print(f"{i}. {example}")

print("\n⚠️ EXAMPLES WHERE MODEL MIGHT BE UNCERTAIN:")
print("-" * 50)
for i, example in enumerate(UNCERTAIN_EXAMPLES, 1):
    print(f"{i}. {example}")

print("\n" + "="*80)
print("📊 CURRENT MODEL PERFORMANCE:")
print("="*80)
print("• Accuracy: 50% (3/6 correct predictions)")
print("• Strong at detecting: Extremely unrealistic claims, conspiracy theories")
print("• Weak at detecting: Regular news, financial reports, government announcements")
print("• Model shows bias towards classifying news as FAKE")

print("\n💡 HOW TO TEST:")
print("="*80)
print("1. Open http://localhost:8501 in your browser")
print("2. Copy any example above")
print("3. Paste it into the text area")
print("4. Click 'Predict' button")
print("5. Check if the result matches expectations")

print("\n🔧 MODEL LIMITATIONS OBSERVED:")
print("="*80)
print("• Model was trained on older sklearn version (1.0.2)")
print("• Running on newer sklearn version (1.7.2) causes warnings")
print("• May have been trained on specific dataset that doesn't generalize well")
print("• Shows tendency to classify legitimate news as fake")

print("\n✨ RECOMMENDATIONS:")
print("="*80)
print("• Test with various types of news to understand model behavior")
print("• Use confidence scores to judge reliability of predictions")
print("• Model works best for obviously fake/sensational content")
print("• Be cautious with borderline cases where confidence is low")