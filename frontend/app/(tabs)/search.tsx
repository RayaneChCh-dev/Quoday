import { Text, StyleSheet, ScrollView } from 'react-native';
import { Colors } from '../../constants';
import Header from '../components/header/Header';
import { TabStyles } from './TabStyle';

interface Quote {
  quote: string;
  author: string;
  category?: string;
  date?: string;
}

export default function SearchScreen() {
  return (
    <>
      <Header title="Search" style={{ backgroundColor: Colors.background }} textStyle={{ color: Colors.black }} />
      <ScrollView style={TabStyles.container}>
        <Text>Search</Text>
      </ScrollView>
    </>
  );
}
