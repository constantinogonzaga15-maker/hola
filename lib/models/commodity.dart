class Commodity {
  final int? id;
  final String name;
  final String? brand;
  final String? size;
  final double price;
  final String? category;
  final DateTime createdAt;

  Commodity({
    this.id,
    required this.name,
    this.brand,
    this.size,
    required this.price,
    this.category,
    required this.createdAt,
  });

  factory Commodity.fromMap(Map<String, dynamic> map) {
    return Commodity(
      id: map['id'] as int?,
      name: map['name'] as String,
      brand: map['brand'] as String?,
      size: map['size'] as String?,
      price: (map['price'] as num).toDouble(),
      category: map['category'] as String?,
      createdAt: DateTime.parse(map['created_at'] as String),
    );
  }

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'name': name,
      'brand': brand,
      'size': size,
      'price': price,
      'category': category,
      'created_at': createdAt.toIso8601String(),
    };
  }

  Commodity copyWith({
    int? id,
    String? name,
    String? brand,
    String? size,
    double? price,
    String? category,
    DateTime? createdAt,
  }) {
    return Commodity(
      id: id ?? this.id,
      name: name ?? this.name,
      brand: brand ?? this.brand,
      size: size ?? this.size,
      price: price ?? this.price,
      category: category ?? this.category,
      createdAt: createdAt ?? this.createdAt,
    );
  }
}