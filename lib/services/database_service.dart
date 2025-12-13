import 'dart:async';
import 'package:path/path.dart';
import 'package:sqflite/sqflite.dart';
import '../models/user.dart';
import '../models/commodity.dart';

class DatabaseService {
  static final DatabaseService instance = DatabaseService._init();
  static Database? _database;

  DatabaseService._init();

  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDB('sarima.db');
    return _database!;
  }

  Future<Database> _initDB(String filePath) async {
    final dbPath = await getDatabasesPath();
    final path = join(dbPath, filePath);

    return await openDatabase(
      path,
      version: 1,
      onCreate: _createDB,
    );
  }

  Future<void> _createDB(Database db, int version) async {
    const idType = 'INTEGER PRIMARY KEY AUTOINCREMENT';
    const textType = 'TEXT';
    const realType = 'REAL';

    await db.execute('''
      CREATE TABLE IF NOT EXISTS users (
        id $idType,
        name $textType,
        username $textType UNIQUE,
        email $textType,
        password_hash $textType,
        role $textType,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
      )
    ''');

    await db.execute('''
      CREATE TABLE IF NOT EXISTS commodities (
        id $idType,
        name $textType NOT NULL,
        brand $textType,
        size $textType,
        price $realType,
        category $textType,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
      )
    ''');
  }

  Future<User> createUser(User user) async {
    final db = await instance.database;
    final id = await db.insert('users', user.toMap());
    return user.copyWith(id: id);
  }

  Future<User?> getUser(int id) async {
    final db = await instance.database;
    final maps = await db.query(
      'users',
      columns: ['id', 'name', 'username', 'email', 'role', 'created_at'],
      where: 'id = ?',
      whereArgs: [id],
    );

    if (maps.isNotEmpty) {
      return User.fromMap(maps.first);
    }
    return null;
  }

  Future<User?> getUserByUsername(String username) async {
    final db = await instance.database;
    final maps = await db.query(
      'users',
      columns: ['id', 'name', 'username', 'email', 'role', 'created_at'],
      where: 'username = ?',
      whereArgs: [username],
    );

    if (maps.isNotEmpty) {
      return User.fromMap(maps.first);
    }
    return null;
  }

  Future<List<User>> getAllUsers() async {
    final db = await instance.database;
    final result = await db.query('users');
    return result.map((json) => User.fromMap(json)).toList();
  }

  Future<int> updateUser(User user) async {
    final db = await instance.database;
    return db.update(
      'users',
      user.toMap(),
      where: 'id = ?',
      whereArgs: [user.id],
    );
  }

  Future<int> deleteUser(int id) async {
    final db = await instance.database;
    return await db.delete(
      'users',
      where: 'id = ?',
      whereArgs: [id],
    );
  }

  Future<Commodity> createCommodity(Commodity commodity) async {
    final db = await instance.database;
    final id = await db.insert('commodities', commodity.toMap());
    return commodity.copyWith(id: id);
  }

  Future<Commodity?> getCommodity(int id) async {
    final db = await instance.database;
    final maps = await db.query(
      'commodities',
      where: 'id = ?',
      whereArgs: [id],
    );

    if (maps.isNotEmpty) {
      return Commodity.fromMap(maps.first);
    }
    return null;
  }

  Future<List<Commodity>> getAllCommodities() async {
    final db = await instance.database;
    final result = await db.query('commodities');
    return result.map((json) => Commodity.fromMap(json)).toList();
  }

  Future<int> updateCommodity(Commodity commodity) async {
    final db = await instance.database;
    return db.update(
      'commodities',
      commodity.toMap(),
      where: 'id = ?',
      whereArgs: [commodity.id],
    );
  }

  Future<int> deleteCommodity(int id) async {
    final db = await instance.database;
    return await db.delete(
      'commodities',
      where: 'id = ?',
      whereArgs: [id],
    );
  }

  Future<void> close() async {
    final db = await instance.database;
    db.close();
  }
}