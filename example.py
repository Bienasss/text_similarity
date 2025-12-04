from text_similarity import TextSimilaritySearch, load_documents_from_pdf_folder


def main():
    try:
        print("Ikeliami PDF dokumentai...")
        documents = load_documents_from_pdf_folder("data", recursive=True)
        print(f"Ikelta {len(documents)} dokumentų\n")
    except Exception as e:
        print(f"Klaida: {e}")
        return
    
    if not documents:
        print("Nerasta dokumentų.")
        return
    
    search_system = TextSimilaritySearch(documents)
    
    queries = [
        "regulamin",
        "instrukcja",
        "statut",
        "ataskaita"
    ]
    
    print("=" * 80)
    print("PAIEŠKOS REZULTATAI")
    print("=" * 80)
    
    for query in queries:
        print(f"\nUžklausa: '{query}'")
        print("-" * 80)
        
        results = search_system.search(query, top_k=3)
        
        if results:
            for i, (document, similarity, idx) in enumerate(results, 1):
                print(f"{i}. [{similarity*100:.2f}%] {document.filename}")
                print(f"   {document.filepath}")
        else:
            print("Nerasta panašių dokumentų.")
        
        print()


if __name__ == "__main__":
    main()
