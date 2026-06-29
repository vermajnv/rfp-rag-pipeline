from app.parser.factory import ParserFactory

def main():
    print("Hello from rfp!")
    parser = ParserFactory.get_parser("concepts_of_physics_by_h.c._verma_volume_1.pdf")

    print (parser)
    parsed_doc = parser.parse("concepts_of_physics_by_h.c._verma_volume_1.pdf")
    print (parsed_doc)

if __name__ == "__main__":
    main()
