class Analysis {
  final int id;
  final String title;
  final DateTime date;
  final Map<String, dynamic> results;

  Analysis({
    required this.id,
    required this.title,
    required this.date,
    required this.results,
  });

  factory Analysis.fromJson(Map<String, dynamic> json) {
    return Analysis(
      id: json['id'] as int,
      title: json['title'] as String,
      date: DateTime.parse(json['date'] as String),
      results: json['results'] as Map<String, dynamic>,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'title': title,
      'date': date.toIso8601String(),
      'results': results,
    };
  }
}