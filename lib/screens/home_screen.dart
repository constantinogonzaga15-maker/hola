import 'package:flutter/material.dart';
import '../models/commodity.dart';
import '../services/database_service.dart';
import '../services/auth_service.dart';
import '../services/python_service.dart';
import 'login_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  List<Commodity> _commodities = [];
  bool _isLoading = true;
  bool _isAdmin = false;

  @override
  void initState() {
    super.initState();
    _loadData();
  }

  Future<void> _loadData() async {
    setState(() => _isLoading = true);
    try {
      final commodities = await DatabaseService.instance.getAllCommodities();
      final isAdmin = await AuthService.instance.isAdmin();
      if (mounted) {
        setState(() {
          _commodities = commodities;
          _isAdmin = isAdmin;
          _isLoading = false;
        });
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Error loading data: ${e.toString()}')),
        );
        setState(() => _isLoading = false);
      }
    }
  }

  Future<void> _handleLogout() async {
    await AuthService.instance.logout();
    if (mounted) {
      Navigator.pushReplacement(
        context,
        MaterialPageRoute(builder: (context) => const LoginScreen()),
      );
    }
  }

  Future<void> _showForecast(Commodity commodity) async {
    try {
      final forecast = await PythonService().fetchSARIMAForecast(commodity.id!);
      if (mounted) {
        showDialog(
          context: context,
          builder: (context) => AlertDialog(
            title: Text('Forecast for ${commodity.name}'),
            content: SizedBox(
              width: double.maxFinite,
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text('Price Forecast for Next 12 Months'),
                  const SizedBox(height: 16),
                  ListView.builder(
                    shrinkWrap: true,
                    itemCount: forecast.length,
                    itemBuilder: (context, index) {
                      final point = forecast[index];
                      return ListTile(
                        title: Text('Month ${index + 1}'),
                        trailing: Text('\$${point['price'].toStringAsFixed(2)}'),
                      );
                    },
                  ),
                ],
              ),
            ),
            actions: [
              TextButton(
                onPressed: () => Navigator.pop(context),
                child: const Text('Close'),
              ),
            ],
          ),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Error fetching forecast: ${e.toString()}')),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('SARIMA Analysis'),
        actions: [
          if (_isAdmin)
            IconButton(
              icon: const Icon(Icons.admin_panel_settings),
              onPressed: () {
                // TODO: Navigate to admin panel
              },
            ),
          IconButton(
            icon: const Icon(Icons.logout),
            onPressed: _handleLogout,
          ),
        ],
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator())
          : RefreshIndicator(
              onRefresh: _loadData,
              child: ListView.builder(
                itemCount: _commodities.length,
                itemBuilder: (context, index) {
                  final commodity = _commodities[index];
                  return ListTile(
                    title: Text(commodity.name),
                    subtitle: Text(
                      commodity.brand ?? 'No brand${commodity.size != null ? ' • ${commodity.size}' : ''}',
                    ),
                    trailing: Text(
                      '\$${commodity.price.toStringAsFixed(2)}',
                      style: Theme.of(context).textTheme.titleMedium,
                    ),
                    onTap: () => _showForecast(commodity),
                  );
                },
              ),
            ),
      floatingActionButton: _isAdmin
          ? FloatingActionButton(
              onPressed: () {
                // TODO: Show add commodity dialog
              },
              child: const Icon(Icons.add),
            )
          : null,
    );
  }
}