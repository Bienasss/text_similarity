from text_similarity import TextSimilaritySearch, load_documents_from_pdf_folder
import sys


def print_results(results, query):
    if not results:
        print(f"\nNerasta panašių dokumentų užklausai: '{query}'")
        return
    
    print(f"\nPaieškos rezultatai užklausai: '{query}'")
    print("=" * 80)
    
    for i, (document, similarity, idx) in enumerate(results, 1):
        similarity_percent = similarity * 100
        print(f"\n{i}. Panašumas: {similarity_percent:.2f}%")
        print(f"   Failas: {document.filename}")
        print(f"   Kelias: {document.filepath}")
        preview = document.text[:200] + "..." if len(document.text) > 200 else document.text
        print(f"   Teksto fragmentas: {preview}")
        print("-" * 80)


def interactive_search(search_system: TextSimilaritySearch):
    print("\n" + "=" * 80)
    print("TEKSTO PANAŠUMŲ PAIEŠKOS SISTEMA")
    print("=" * 80)
    print(f"Ikelta dokumentų: {search_system.get_document_count()}")
    print(f"Zodyno dydis: {len(search_system.get_vocabulary())} zodziu")
    print("\nIveskite paieškos užklausą (arba 'quit' išėjimui)")
    print("=" * 80)
    
    while True:
        try:
            query = input("\nUžklausa: ").strip()
            
            if query.lower() in ['quit', 'exit', 'q', 'iseiti']:
                print("\nIki pasimatymo!")
                break
            
            if not query:
                print("Prašome įvesti užklausą!")
                continue
            
            results = search_system.search(query, top_k=5)
            print_results(results, query)
            
        except KeyboardInterrupt:
            print("\n\nIki pasimatymo!")
            break
        except Exception as e:
            print(f"\nKlaida: {e}")


def main():
    data_folder = "data"
    
    try:
        print(f"Ikeliami PDF dokumentai iš '{data_folder}'...")
        documents = load_documents_from_pdf_folder(data_folder, recursive=True)
        print(f"Sekmingai ikelta {len(documents)} dokumentų iš '{data_folder}'")
    except Exception as e:
        print(f"Klaida ikeliant dokumentus: {e}")
        sys.exit(1)
    
    if not documents:
        print("Nerasta dokumentų. Patikrinkite, ar 'data' aplankale yra PDF failai.")
        sys.exit(1)
    
    try:
        print("Kuriamas paieškos indeksas...")
        search_system = TextSimilaritySearch(documents)
        print("Paieškos sistema sukurta sekmingai!")
    except Exception as e:
        print(f"Klaida kuriant paieškos sistemą: {e}")
        sys.exit(1)
    
    interactive_search(search_system)


if __name__ == "__main__":
    main()
