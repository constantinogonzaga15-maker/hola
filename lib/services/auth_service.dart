import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import '../models/user.dart';
import '../services/database_service.dart';

class AuthService {
  static final AuthService instance = AuthService._init();
  final _storage = const FlutterSecureStorage();
  User? _currentUser;

  AuthService._init();

  Future<User?> get currentUser async {
    if (_currentUser != null) return _currentUser;
    
    // Try to get stored user ID
    final userId = await _storage.read(key: 'user_id');
    if (userId == null) return null;

    // Get user from database
    _currentUser = await DatabaseService.instance.getUser(int.parse(userId));
    return _currentUser;
  }

  Future<bool> login(String username, String password) async {
    try {
      // Call your Python backend's login endpoint
      // For now, we'll just simulate with a direct DB query
      final user = await DatabaseService.instance.getUserByUsername(username);
      if (user != null) {
        // In real app, verify password with backend
        _currentUser = user;
        await _storage.write(key: 'user_id', value: user.id.toString());
        return true;
      }
      return false;
    } catch (e) {
      return false;
    }
  }

  Future<void> logout() async {
    _currentUser = null;
    await _storage.delete(key: 'user_id');
  }

  Future<bool> isAuthenticated() async {
    final user = await currentUser;
    return user != null;
  }

  Future<bool> isAdmin() async {
    final user = await currentUser;
    return user?.role == 'Admin';
  }
}