from main import main


def test_main(capsys):
    main()
    captured = capsys.readouterr()
    assert "Hello from engineering-mathematics-notes!" in captured.out
