"""
Simple demo mode - tests LLM and movie lookup independently
"""
import sys
sys.path.insert(0, '/Users/nikhilchivukula/Code/Cinelog/backend')

from app.services import llm_parser, tmdb_lookup

# Test 1: Try LLM parsing with better text
test_cases = [
    "Watched Tenet at the theater today, it was confusing but visually amazing, 7/10",
    "I watched Inception on Netflix last night and absolutely loved it! 9/10",
    "Just finished watching Dune on theater yesterday, epic! 8.5/10",
]

print("=" * 60)
print("Testing LLM Extraction")
print("=" * 60)

for text in test_cases:
    print(f"\nInput: {text}")
    try:
        result = llm_parser.extract_movie_info(text)
        print(f"✓ Extracted: {result}")
        
        # Try TMDb lookup
        print(f"  Looking up on TMDb: {result['title']}")
        tmdb_result = tmdb_lookup.search_movie(result['title'], result.get('year'))
        if tmdb_result:
            print(f"  ✓ Found: {tmdb_result['title']} ({tmdb_result.get('release_date', 'N/A')})")
    except Exception as e:
        print(f"✗ Error: {e}")

print("\n" + "=" * 60)
print("Done!")
