import json
import unittest
from unittest.mock import patch, MagicMock
from pokemon_service import PokemonService
from pokemon_name_translator import PokemonNameTranslator
from pokemon_report import PokemonReport

def mocked_pokemon_info(pokemon_name):
    with open("result.json") as result:
        return json.load(result)

def mocked_pokemon_name_translation(text, target_language):
    return "pikachu-fr"

class TestMain(unittest.TestCase):
    @patch("pokemon_service.PokemonService.get_pokemon_info", side_effect=mocked_pokemon_info)
    @patch("pokemon_name_translator.PokemonNameTranslator.__init__", return_value=None)
    @patch("pokemon_name_translator.PokemonNameTranslator.translate", side_effect=mocked_pokemon_name_translation)
    @patch("pokemon_report.PokemonReport.generate_report")
    def test_main_success(self, mock_generate_report, mock_translate, mock_init, mock_get_info):
        service = PokemonService()
        data = service.get_pokemon_info("pikachu")
        self.assertEqual(data["name"], "pikachu")

        translator = PokemonNameTranslator()
        translated_name = translator.translate(data["name"], "fr")
        self.assertEqual(translated_name, "pikachu-fr")

        report = PokemonReport()
        report.generate_report(data, translated_name, output_pdf="pokemon_report.pdf")

        mock_generate_report.assert_called_once_with(data, translated_name, output_pdf="pokemon_report.pdf")


if __name__ == "__main__":
    unittest.main()