import 'dart:convert';
import 'package:http/http.dart' as http;

class PythonService {
  static const String baseUrl = 'http://localhost:5000'; // Python backend URL

  Future<List<Map<String, dynamic>>> fetchSARIMAForecast(int commodityId, {int periods = 12}) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/forecast/$commodityId?periods=$periods'),
      );

      if (response.statusCode == 200) {
        List<dynamic> data = json.decode(response.body);
        return List<Map<String, dynamic>>.from(data);
      } else {
        throw Exception('Failed to load forecast');
      }
    } catch (e) {
      throw Exception('Failed to connect to Python backend: $e');
    }
  }

  Future<Map<String, dynamic>> analyzeCommodity(int commodityId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/analyze/$commodityId'),
      );

      if (response.statusCode == 200) {
        return json.decode(response.body);
      } else {
        throw Exception('Failed to load analysis');
      }
    } catch (e) {
      throw Exception('Failed to connect to Python backend: $e');
    }
  }
}